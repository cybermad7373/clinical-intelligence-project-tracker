"""Import changes from exports/CIP_Project_Tracker.xlsx back into data/*.json.

Usage:
    python scripts/import_xlsx.py
    python scripts/import_xlsx.py --xlsx exports/CIP_Project_Tracker.xlsx --dry-run

Reads:
  - Tasks sheet: updates existing tasks by ID and appends new rows with valid ID + Stage.
  - Stages sheet: syncs Gate status and Sign-off date into data/stages.json.
  - Risks & Decisions sheet: syncs Owner, Needed by, Status, and Notes into data/risks.json.
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import date, datetime, timezone
from pathlib import Path

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
VALID_STATUSES = {"Not started", "In progress", "Blocked", "Done"}


def clean_str(val) -> str:
    if val is None:
        return ""
    return str(val).strip()


def clean_date(val) -> str:
    if val is None or val == "":
        return ""
    if isinstance(val, datetime):
        return val.date().isoformat()
    if isinstance(val, date):
        return val.isoformat()
    s = str(val).strip()
    for fmt in ("%Y-%m-%d", "%d %b %Y", "%d-%b-%Y", "%d/%m/%Y", "%m/%d/%Y"):
        try:
            return datetime.strptime(s, fmt).date().isoformat()
        except ValueError:
            pass
    return s


def clean_pct(val, status: str) -> int:
    if status == "Done":
        return 100
    if status == "Not started":
        return 0
    if val is None or val == "":
        return 0
    if isinstance(val, str):
        s = val.strip().rstrip("%").strip()
        try:
            num = float(s)
        except ValueError:
            return 0
        if "%" in val or num > 1:
            return max(0, min(100, round(num)))
        return max(0, min(100, round(num * 100)))
    try:
        num = float(val)
    except (TypeError, ValueError):
        return 0
    if 0 < num <= 1:
        return max(0, min(100, round(num * 100)))
    return max(0, min(100, round(num)))


def clean_points(val) -> int | float:
    if val is None or val == "":
        return 0
    try:
        num = float(val)
    except (TypeError, ValueError):
        return 0
    return int(num) if num.is_integer() else round(num, 1)


def header_map(ws) -> dict[str, int]:
    row = next(ws.iter_rows(min_row=1, max_row=1, values_only=True), ())
    return {clean_str(name).lower(): idx for idx, name in enumerate(row) if clean_str(name)}


def get_col(row: tuple, hmap: dict[str, int], *names: str):
    for name in names:
        idx = hmap.get(name.lower())
        if idx is not None and idx < len(row):
            return row[idx]
    return None


def import_workbook(xlsx_path: Path, dry_run: bool = False) -> tuple[int, int, int]:
    wb = load_workbook(xlsx_path, data_only=True)
    now_iso = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    today_iso = date.today().isoformat()

    # 1. Tasks
    tasks_path = ROOT / "data" / "tasks.json"
    tasks_data = json.loads(tasks_path.read_text(encoding="utf-8"))
    existing_list = tasks_data.get("tasks", [])
    by_id = {t["id"]: t for t in existing_list}
    task_changes = 0

    if "Tasks" in wb.sheetnames:
        ws = wb["Tasks"]
        hmap = header_map(ws)
        seen_ids: set[str] = set()
        updated_tasks: list[dict] = []

        for row in ws.iter_rows(min_row=2, values_only=True):
            tid = clean_str(get_col(row, hmap, "ID"))
            if not tid:
                continue
            seen_ids.add(tid)
            prev = dict(by_id.get(tid, {}))
            status = clean_str(get_col(row, hmap, "Status")) or prev.get("status") or "Not started"
            if status not in VALID_STATUSES:
                status = prev.get("status") or "Not started"

            pct = clean_pct(get_col(row, hmap, "% complete"), status)
            actual_end = clean_date(get_col(row, hmap, "Actual end"))
            if status == "Done" and not actual_end:
                actual_end = prev.get("actual_end") or today_iso

            candidate = {
                "id": tid,
                "stage": clean_str(get_col(row, hmap, "Stage")) or prev.get("stage", ""),
                "task": clean_str(get_col(row, hmap, "Task")) or prev.get("task", ""),
                "repo": clean_str(get_col(row, hmap, "Repo")) or prev.get("repo", ""),
                "owner": clean_str(get_col(row, hmap, "Owner")),
                "reviewer": clean_str(get_col(row, hmap, "Reviewer")),
                "points": clean_points(get_col(row, hmap, "Points")),
                "start": clean_date(get_col(row, hmap, "Planned start", "Start")),
                "end": clean_date(get_col(row, hmap, "Planned end", "End")),
                "status": status,
                "pct": pct,
                "depends": clean_str(get_col(row, hmap, "Depends on", "Depends")),
                "deliverable": clean_str(get_col(row, hmap, "Deliverable")),
                "notes": clean_str(get_col(row, hmap, "Notes")),
            }
            if actual_end:
                candidate["actual_end"] = actual_end

            # Compare core fields with previous entry
            core_keys = ("stage", "task", "repo", "owner", "reviewer", "points", "start", "end",
                         "status", "pct", "actual_end", "depends", "deliverable", "notes")
            changed = tid not in by_id or any(candidate.get(k, "") != prev.get(k, "") for k in core_keys)

            if tid in by_id:
                for extra in ("created_at", "updated_at", "updated_by_name"):
                    if extra in prev and extra not in candidate:
                        candidate[extra] = prev[extra]
            if changed:
                task_changes += 1
                candidate["updated_at"] = now_iso
                candidate["updated_by_name"] = "Excel sync"
                if "created_at" not in candidate and tid not in by_id:
                    candidate["created_at"] = now_iso

            updated_tasks.append(candidate)

        if task_changes and not dry_run:
            tasks_path.write_text(json.dumps({"tasks": updated_tasks}, indent=1) + "\n", encoding="utf-8")

    # 2. Stages
    stages_path = ROOT / "data" / "stages.json"
    stages_data = json.loads(stages_path.read_text(encoding="utf-8"))
    stage_changes = 0
    if "Stages" in wb.sheetnames:
        ws = wb["Stages"]
        hmap = header_map(ws)
        by_stage = {s["id"]: s for s in stages_data.get("stages", [])}
        for row in ws.iter_rows(min_row=2, values_only=True):
            sid = clean_str(get_col(row, hmap, "Stage"))
            if not sid or sid not in by_stage:
                continue
            st = by_stage[sid]
            gate_status = clean_str(get_col(row, hmap, "Gate status")) or "Open"
            signoff = clean_date(get_col(row, hmap, "Sign-off date"))
            if st.get("gate_status", "Open") != gate_status or st.get("signoff_date", "") != signoff:
                stage_changes += 1
                st["gate_status"] = gate_status
                if signoff:
                    st["signoff_date"] = signoff
                else:
                    st.pop("signoff_date", None)
        if stage_changes and not dry_run:
            stages_path.write_text(json.dumps(stages_data, indent=1) + "\n", encoding="utf-8")

    # 3. Risks & Decisions
    risks_path = ROOT / "data" / "risks.json"
    risks_data = json.loads(risks_path.read_text(encoding="utf-8"))
    risk_changes = 0
    if "Risks & Decisions" in wb.sheetnames:
        ws = wb["Risks & Decisions"]
        hmap = header_map(ws)
        by_risk = {x["id"]: x for x in risks_data.get("items", [])}
        for row in ws.iter_rows(min_row=2, values_only=True):
            rid = clean_str(get_col(row, hmap, "#"))
            if not rid or rid not in by_risk:
                continue
            rk = by_risk[rid]
            new_owner = clean_str(get_col(row, hmap, "Owner")) or rk.get("owner", "")
            new_needed = clean_date(get_col(row, hmap, "Needed by")) or None
            new_status = clean_str(get_col(row, hmap, "Status")) or rk.get("status", "Open")
            new_notes = clean_str(get_col(row, hmap, "Notes"))
            if (rk.get("owner", "") != new_owner or rk.get("needed_by") != new_needed
                    or rk.get("status", "Open") != new_status or rk.get("notes", "") != new_notes):
                risk_changes += 1
                rk["owner"] = new_owner
                rk["needed_by"] = new_needed
                rk["status"] = new_status
                rk["notes"] = new_notes
        if risk_changes and not dry_run:
            risks_path.write_text(json.dumps(risks_data, indent=1) + "\n", encoding="utf-8")

    return task_changes, stage_changes, risk_changes


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--xlsx", default=str(ROOT / "exports" / "CIP_Project_Tracker.xlsx"))
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    xlsx_path = Path(args.xlsx)
    if not xlsx_path.exists():
        print(f"Workbook not found: {xlsx_path}", file=sys.stderr)
        return 1
    tc, sc, rc = import_workbook(xlsx_path, dry_run=args.dry_run)
    prefix = "[dry-run] " if args.dry_run else ""
    print(f"{prefix}imported {xlsx_path.name}: {tc} task(s), {sc} stage(s), {rc} risk(s)/decision(s) updated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
