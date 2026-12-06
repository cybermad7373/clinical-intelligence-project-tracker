"""Build exports/CIP_Project_Tracker.xlsx from data/*.json.

Usage:
    python scripts/build_xlsx.py            # writes exports/CIP_Project_Tracker.xlsx
    python scripts/build_xlsx.py --no-recalc

Every Dashboard number is a formula over the Tasks sheet. When LibreOffice
(soffice) is on PATH the workbook is recalculated so the numbers show even in
viewers that do not calculate formulas (GitHub, VS Code previews, Outlook).
Without recalculation those viewers show the Dashboard as empty; Excel itself
recalculates on open.

The workbook carries no planned, actual or due dates. Status is the overall
points-weighted completion; the only status inputs are status and % complete.
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = Path(__file__).resolve().parents[1]
PEOPLE = ["Ruthravarshan", "Gopikasri", "Dharshini"]
STATUSES = ["Not started", "In progress", "Blocked", "Done"]
REPOS = ["Frontend", "Backend", "MCP", "Docs", "Ops"]
GATE_STATUSES = ["Open", "Passed", "Blocked"]
RISK_STATUSES = ["Open", "In progress", "Mitigated", "Closed"]

ACCENT = "0B6E78"
HEAD = PatternFill("solid", fgColor="EEF0F2")
EDIT = PatternFill("solid", fgColor="FFF8DB")
THIN = Side(style="thin", color="DFE3E6")
BOX = Border(top=THIN, bottom=THIN, left=THIN, right=THIN)
BOLD = Font(bold=True)
TITLE = Font(bold=True, size=16)
SUB = Font(color="6F7881", size=10)
PCT = "0%"


def load(name: str) -> dict:
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


def header(ws, row: int, cols: list[str]) -> None:
    for i, c in enumerate(cols, 1):
        cell = ws.cell(row=row, column=i, value=c)
        cell.font = BOLD
        cell.fill = HEAD
        cell.border = BOX
        cell.alignment = Alignment(vertical="center", wrap_text=True)


def build(out: Path) -> None:
    tasks = load("tasks.json")["tasks"]
    stages = load("stages.json")["stages"]
    risks = load("risks.json")["items"]
    n = max(2, len(tasks) + 1)  # last data row on Tasks

    wb = Workbook()
    dash = wb.active
    dash.title = "Dashboard"
    ws = wb.create_sheet("Tasks")
    st = wb.create_sheet("Stages")
    rk = wb.create_sheet("Risks & Decisions")
    how = wb.create_sheet("How to use")

    # Tasks: no planned, actual or due dates.
    cols = ["ID", "Stage", "Task", "Repo", "Owner", "Reviewer", "Points",
            "Status", "% complete", "Completion", "Earned pts", "Depends on",
            "Deliverable", "Notes"]
    header(ws, 1, cols)
    for r, t in enumerate(tasks, 2):
        pct_val = 1.0 if t.get("status") == "Done" else (0.0 if t.get("status") == "Not started" else (t.get("pct") or 0) / 100)
        vals = [t["id"], t["stage"], t["task"], t["repo"], t.get("owner") or "", t.get("reviewer") or "", t.get("points") or 0,
                t.get("status") or "Not started", pct_val,
                f'=IF(H{r}="Done",1,IF(OR(H{r}="In progress",H{r}="Blocked"),I{r},0))', f"=G{r}*J{r}",
                t.get("depends") or "", t.get("deliverable") or "", t.get("notes") or ""]
        for c, v in enumerate(vals, 1):
            cell = ws.cell(row=r, column=c, value=v)
            cell.border = BOX
            cell.alignment = Alignment(vertical="top", wrap_text=c in (3, 13, 14))
        ws.cell(row=r, column=9).number_format = PCT
        ws.cell(row=r, column=10).number_format = PCT
        ws.cell(row=r, column=11).number_format = "0.0"
        for c in (5, 6, 8, 9, 12, 13, 14):
            ws.cell(row=r, column=c).fill = EDIT
    for i, w in enumerate([9, 6, 58, 10, 15, 13, 7, 13, 10, 11, 10, 14, 36, 30], 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = "D2"
    ws.auto_filter.ref = f"A1:N{n}"
    dv = DataValidation(type="list", formula1='"' + ",".join(STATUSES) + '"', allow_blank=False)
    dv.add(f"H2:H{n}")
    ws.add_data_validation(dv)
    dvo = DataValidation(type="list", formula1='"' + ",".join(PEOPLE) + '"', allow_blank=True)
    dvo.add(f"E2:F{n}")
    ws.add_data_validation(dvo)
    dvr = DataValidation(type="list", formula1='"' + ",".join(REPOS) + '"', allow_blank=False)
    dvr.add(f"D2:D{n}")
    ws.add_data_validation(dvr)
    for status, color in (("Done", "DDF3E6"), ("Blocked", "FBE3E1"), ("In progress", "E3ECFB")):
        ws.conditional_formatting.add(f"H2:H{n}", FormulaRule(formula=[f'$H2="{status}"'], fill=PatternFill("solid", fgColor=color)))

    # Stages: no window or sign-off date.
    header(st, 1, ["Stage", "Name", "Goal", "Exit gate", "Points", "Earned", "% complete", "Tasks", "Done", "Gate status"])
    sn = max(2, len(stages) + 1)
    for r, s in enumerate(stages, 2):
        vals = [s["id"], s["name"], s["goal"], s["gate"],
                f"=SUMIF(Tasks!$B$2:$B${n},A{r},Tasks!$G$2:$G${n})",
                f"=SUMIF(Tasks!$B$2:$B${n},A{r},Tasks!$K$2:$K${n})",
                f"=IF(E{r}=0,0,F{r}/E{r})",
                f"=COUNTIF(Tasks!$B$2:$B${n},A{r})",
                f'=COUNTIFS(Tasks!$B$2:$B${n},A{r},Tasks!$H$2:$H${n},"Done")',
                s.get("gate_status") or "Open"]
        for c, v in enumerate(vals, 1):
            cell = st.cell(row=r, column=c, value=v)
            cell.border = BOX
            cell.alignment = Alignment(vertical="top", wrap_text=c in (3, 4))
        st.cell(row=r, column=7).number_format = PCT
        st.cell(row=r, column=10).fill = EDIT
    for i, w in enumerate([7, 28, 48, 48, 8, 8, 10, 7, 7, 11], 1):
        st.column_dimensions[get_column_letter(i)].width = w
    st.freeze_panes = "C2"
    dvg = DataValidation(type="list", formula1='"' + ",".join(GATE_STATUSES) + '"', allow_blank=False)
    dvg.add(f"J2:J{sn}")
    st.add_data_validation(dvg)

    # Risks & Decisions: no needed-by date.
    header(rk, 1, ["#", "Type", "Item", "Blocks", "Owner", "Status", "Notes"])
    rn = max(2, len(risks) + 1)
    for r, x in enumerate(risks, 2):
        for c, v in enumerate([x["id"], x["type"], x["item"], x["blocks"], x["owner"], x["status"], x.get("notes", "")], 1):
            cell = rk.cell(row=r, column=c, value=v)
            cell.border = BOX
            cell.alignment = Alignment(vertical="top", wrap_text=c in (3, 7))
        rk.cell(row=r, column=6).fill = EDIT
        rk.cell(row=r, column=7).fill = EDIT
    for i, w in enumerate([6, 10, 60, 24, 22, 12, 40], 1):
        rk.column_dimensions[get_column_letter(i)].width = w
    dvrk = DataValidation(type="list", formula1='"' + ",".join(RISK_STATUSES) + '"', allow_blank=False)
    dvrk.add(f"F2:F{rn}")
    rk.add_data_validation(dvrk)

    # Dashboard: completion only, no overdue or per-stage end date.
    dash["A1"] = "CIP project dashboard"
    dash["A1"].font = TITLE
    dash["A2"] = "Auto-synced two ways with data/*.json, README.md, GitHub Wiki, and the web UI via GitHub Actions."
    dash["A2"].font = SUB
    labels = [("Overall completion", f"=IF(SUM(Tasks!$G$2:$G${n})=0,0,SUM(Tasks!$K$2:$K${n})/SUM(Tasks!$G$2:$G${n}))", PCT),
              ("Points earned", f"=SUM(Tasks!$K$2:$K${n})", "0.0"),
              ("Points planned", f"=SUM(Tasks!$G$2:$G${n})", "0"),
              ("Tasks done", f'=COUNTIF(Tasks!$H$2:$H${n},"Done")', "0"),
              ("In progress", f'=COUNTIF(Tasks!$H$2:$H${n},"In progress")', "0"),
              ("Blocked", f'=COUNTIF(Tasks!$H$2:$H${n},"Blocked")', "0")]
    for i, (lab, f, fmt) in enumerate(labels):
        c = 1 + i
        dash.cell(row=4, column=c, value=lab).font = SUB
        v = dash.cell(row=5, column=c, value=f)
        v.font = Font(bold=True, size=18, color=ACCENT if i == 0 else "14181C")
        v.number_format = fmt
        dash.column_dimensions[get_column_letter(c)].width = 17
    row = 8
    header(dash, row, ["Person", "Points", "Earned", "% complete", "Tasks", "Done", "Blocked"])
    for i, p in enumerate(PEOPLE, row + 1):
        vals = [p, f"=SUMIF(Tasks!$E$2:$E${n},A{i},Tasks!$G$2:$G${n})", f"=SUMIF(Tasks!$E$2:$E${n},A{i},Tasks!$K$2:$K${n})",
                f"=IF(B{i}=0,0,C{i}/B{i})", f"=COUNTIF(Tasks!$E$2:$E${n},A{i})",
                f'=COUNTIFS(Tasks!$E$2:$E${n},A{i},Tasks!$H$2:$H${n},"Done")', f'=COUNTIFS(Tasks!$E$2:$E${n},A{i},Tasks!$H$2:$H${n},"Blocked")']
        for c, v in enumerate(vals, 1):
            cell = dash.cell(row=i, column=c, value=v)
            cell.border = BOX
        dash.cell(row=i, column=4).number_format = PCT
        dash.cell(row=i, column=3).number_format = "0.0"
    row = 14
    header(dash, row, ["Stage", "Name", "Points", "Earned", "% complete", "Done / tasks"])
    for i, s in enumerate(stages, row + 1):
        r2 = i - row + 1
        vals = [s["id"], s["name"], f"=Stages!E{r2}", f"=Stages!F{r2}", f"=Stages!G{r2}", f'=Stages!I{r2}&" / "&Stages!H{r2}']
        for c, v in enumerate(vals, 1):
            cell = dash.cell(row=i, column=c, value=v)
            cell.border = BOX
        dash.cell(row=i, column=4).number_format = "0.0"
        dash.cell(row=i, column=5).number_format = PCT
    dash.column_dimensions["B"].width = 30

    how["A1"] = "How to use this file"
    how["A1"].font = TITLE
    lines = [
        "1. Two-way GitHub sync: Pull dev before editing this Excel file, edit the yellow cells, save, and push to dev. main publishes the live site.",
        "2. GitHub Actions automatically runs import_xlsx.py -> updates data/*.json -> refreshes README.md, Wiki, plan.js, and the Web UI.",
        "3. Updating tasks in the Web UI (GitHub Sync) or GitHub Issues also updates data/tasks.json and rebuilds this Excel workbook.",
        "4. Do NOT edit gray/formula columns (Completion, Earned pts, Dashboard, Stages totals) — they recalculate automatically.",
        "5. Status values: Not started / In progress / Blocked / Done. Done = merged to dev with the deliverable demonstrable.",
        "6. Overall % = sum(points x completion) / sum(points). Done counts 100%, Not started 0%.",
        "7. This workbook has no planned, actual or due dates. Do not add date columns; status is overall completion only.",
    ]
    for i, line in enumerate(lines, 3):
        how.cell(row=i, column=1, value=line)
    how.column_dimensions["A"].width = 125

    out.parent.mkdir(parents=True, exist_ok=True)
    wb.save(out)


def recalc(path: Path) -> bool:
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if not soffice:
        return False
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([soffice, "--headless", "--calc", "--convert-to", "xlsx:Calc MS Excel 2007 XML", "--outdir", tmp, str(path)],
                       check=True, capture_output=True, timeout=180)
        shutil.copyfile(Path(tmp) / path.name, path)
    return True


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "exports" / "CIP_Project_Tracker.xlsx"))
    ap.add_argument("--no-recalc", action="store_true")
    a = ap.parse_args()
    out = Path(a.out)
    build(out)
    done = False if a.no_recalc else recalc(out)
    print(f"wrote {out} ({'recalculated' if done else 'formulas only; Excel recalculates on open'})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
