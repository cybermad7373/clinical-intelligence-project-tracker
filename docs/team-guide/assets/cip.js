/* CIP team guide: shared shell, appearance settings, small UI helpers. */
(function () {
  const TRACKER_URL = "../../index.html";
  const DOCS_URL = "https://cybermad7373.github.io/clinical-intelligence-project-tracker/docs/team-guide/";
  const PAGES = [
    ["Start", [
      ["index.html", "Start here"],
      ["get-started-pubmed.html", "Get started: PubMed v0.1"],
    ]],
    ["How CIP works", [
      ["01-architecture-overview.html", "Architecture"],
      ["02-functional-flow.html", "Functional flow"],
      ["07-integration-contracts.html", "Integration contracts"],
      ["09-platform-catalogue.html", "Platform catalogue (16 servers)"],
    ]],
    ["Delivery", [
      ["../../index.html#overview", "Common Team Dashboard", true],
      ["../../index.html#team", "Team & Profiles (3)", true],
      ["03-delivery-plan.html", "Delivery plan"],
      ["04-tasks-ruthravarshan.html", "Tasks: Ruthravarshan"],
      ["05-tasks-gopikasri.html", "Tasks: Gopikasri"],
      ["06-tasks-dharshini.html", "Tasks: Dharshini"],
    ]],
    ["Team", [
      ["08-onboarding-and-ways-of-working.html", "Onboarding & ways of working"],
    ]],
  ];
  const FLAT = PAGES.flatMap(g => g[1]).filter(p => !p[2]);
  const here = (location.pathname.split("/").pop() || "index.html");

  const store = {
    get(k) { try { return localStorage.getItem("cip." + k); } catch (e) { return null; } },
    set(k, v) { try { localStorage.setItem("cip." + k, v); } catch (e) {} },
  };
  const ACCENTS = [["#0b6e78", "Teal"], ["#2255c4", "Blue"], ["#4f46b8", "Indigo"], ["#1f7a4a", "Green"], ["#475569", "Slate"], ["#a3324a", "Crimson"], ["#9a5b00", "Amber"]];

  function lum(hex) {
    const n = parseInt(hex.slice(1), 16), c = [(n >> 16) & 255, (n >> 8) & 255, n & 255].map(v => { v /= 255; return v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; });
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2];
  }
  function applyAccent(hex) {
    if (!/^#[0-9a-f]{6}$/i.test(hex || "")) return;
    const r = document.documentElement.style;
    r.setProperty("--accent", hex);
    r.setProperty("--acc-ink", lum(hex) > .4 ? "#111" : "#fff");
  }
  function applyTheme(t) {
    if (t === "light" || t === "dark") document.documentElement.dataset.theme = t;
    else delete document.documentElement.dataset.theme;
  }
  applyAccent(store.get("accent"));
  applyTheme(store.get("theme"));

  const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  window.CIP = { esc, store, TRACKER_URL, DOCS_URL: "", applyAccent };

  function standalone() {
    const main = document.querySelector("main");
    main.querySelectorAll('a[href$=".html"], a[href*=".html#"]').forEach(a => { a.href = DOCS_URL; a.target = "_blank"; a.rel = "noopener"; });
    return main;
  }
  function shell() {
    const main = document.querySelector("main");
    if (!main || document.querySelector(".top")) return;
    const solo = document.body.hasAttribute("data-standalone");
    if (solo) standalone();
    main.classList.add("main");
    const logo = '<svg width="26" height="26" viewBox="0 0 26 26" aria-hidden="true"><rect x="1" y="1" width="24" height="24" rx="7" fill="var(--accent)"/><path d="M8 13h10M13 8v10" stroke="var(--acc-ink)" stroke-width="2.4" stroke-linecap="round"/></svg>';
    const top = document.createElement("header");
    top.className = "top";
    top.innerHTML = `<button class="iconbtn menu-btn" id="menuBtn" aria-label="Open navigation"><svg width="18" height="18" viewBox="0 0 18 18"><path d="M2 4h14M2 9h14M2 14h14" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></button>
      <a class="brand" href="index.html">${logo}<span>CIP <small>· Clinical Intelligence Platform · team guide</small></span></a>
      <span class="sp"></span>
      <button class="iconbtn" id="apprBtn" aria-label="Appearance: theme and accent colour" aria-expanded="false"><svg width="18" height="18" viewBox="0 0 20 20"><circle cx="10" cy="10" r="7.5" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M10 2.5a7.5 7.5 0 0 1 0 15z" fill="currentColor"/></svg></button>
      <div class="pop" id="pop" role="dialog" aria-label="Appearance">
        <h5>Theme</h5>
        <div class="seg" id="themeSeg" style="margin-bottom:14px"><button data-t="system">System</button><button data-t="light">Light</button><button data-t="dark">Dark</button></div>
        <h5>Accent colour</h5>
        <div class="sw" id="sw">${ACCENTS.map(a => `<button style="background:${a[0]}" data-c="${a[0]}" title="${a[1]}" aria-label="${a[1]}"></button>`).join("")}
          <label>Custom <input type="color" id="customC" value="#0b6e78"></label></div>
        <button class="btn" id="resetAppr" style="width:100%">Reset to default</button>
      </div>`;
    const side = document.createElement("nav");
    side.className = "side"; side.id = "side"; side.setAttribute("aria-label", "Guide pages");
    side.innerHTML = PAGES.map(([g, items]) => `<h6>${g}</h6>` + items.map(([href, label, ext]) =>
      `<a href="${href}"${ext ? ' target="_blank" rel="noopener"' : ""}${href === here ? ' aria-current="page"' : ""}><span class="dot"></span>${label}${ext ? '<span class="ext">↗</span>' : ""}</a>`).join("")).join("");
    const layout = document.createElement("div");
    layout.className = "layout";
    main.before(top); main.before(layout); layout.append(side, main);
    if (solo) {
      side.innerHTML = `<h6>This page</h6><a href="#" aria-current="page"><span class="dot"></span>Get started: PubMed v0.1</a><h6>Everything else</h6><a href="${DOCS_URL}" target="_blank" rel="noopener"><span class="dot"></span>Full CIP team guide<span class="ext">↗</span></a><a href="${TRACKER_URL}" target="_blank" rel="noopener"><span class="dot"></span>Project tracker (live)<span class="ext">↗</span></a>`;
      top.querySelector(".brand").href = DOCS_URL;
    }

    const i = solo ? -1 : FLAT.findIndex(p => p[0] === here);
    if (i >= 0 && !main.querySelector(".pager")) {
      const prev = FLAT[i - 1], next = FLAT[i + 1];
      const pg = document.createElement("div"); pg.className = "pager";
      pg.innerHTML = (prev ? `<a href="${prev[0]}"><small>Previous</small>${prev[1]}</a>` : "<span style='flex:1'></span>") + (next ? `<a class="next" href="${next[0]}"><small>Next</small>${next[1]}</a>` : "<span style='flex:1'></span>");
      main.append(pg);
    }
    const ft = document.createElement("div"); ft.className = "foot";
    ft.innerHTML = "CIP · Clinical Intelligence Platform · team guide, revised 30 Nov 2026. Sources of truth: <code>docs/ARCHITECTURE.md</code>, <code>docs/TRD.md</code>, <code>clinical-intelligence-mcp/registry/</code>. Where this guide and those files disagree, the files win.";
    main.append(ft);

    const pop = top.querySelector("#pop"), ab = top.querySelector("#apprBtn");
    const sync = () => {
      const t = store.get("theme") || "system", c = (store.get("accent") || "#0b6e78").toLowerCase();
      pop.querySelectorAll("#themeSeg button").forEach(b => b.setAttribute("aria-pressed", b.dataset.t === t));
      pop.querySelectorAll("#sw button").forEach(b => b.setAttribute("aria-pressed", b.dataset.c === c));
      pop.querySelector("#customC").value = c;
    };
    sync();
    ab.addEventListener("click", e => { e.stopPropagation(); const o = pop.classList.toggle("open"); ab.setAttribute("aria-expanded", o); });
    document.addEventListener("click", e => { if (!pop.contains(e.target) && e.target !== ab) { pop.classList.remove("open"); ab.setAttribute("aria-expanded", false); } });
    pop.querySelectorAll("#themeSeg button").forEach(b => b.addEventListener("click", () => { store.set("theme", b.dataset.t); applyTheme(b.dataset.t); sync(); }));
    pop.querySelectorAll("#sw button").forEach(b => b.addEventListener("click", () => { store.set("accent", b.dataset.c); applyAccent(b.dataset.c); sync(); }));
    pop.querySelector("#customC").addEventListener("input", e => { store.set("accent", e.target.value); applyAccent(e.target.value); sync(); });
    pop.querySelector("#resetAppr").addEventListener("click", () => { store.set("accent", "#0b6e78"); store.set("theme", "system"); applyAccent("#0b6e78"); applyTheme("system"); sync(); });
    top.querySelector("#menuBtn").addEventListener("click", () => side.classList.toggle("open"));
  }

  function helpers() {
    document.querySelectorAll("pre").forEach(pre => {
      if (pre.querySelector(".copy")) return;
      const b = document.createElement("button"); b.className = "copy"; b.type = "button"; b.textContent = "Copy";
      b.addEventListener("click", async () => {
        const txt = (pre.querySelector("code") || pre).innerText.replace(/\nCopy$/, "");
        try { await navigator.clipboard.writeText(txt); b.textContent = "Copied"; } catch (e) { b.textContent = "Select and copy"; }
        setTimeout(() => b.textContent = "Copy", 1600);
      });
      pre.append(b);
    });
    document.querySelectorAll("[data-tabs]").forEach(box => {
      const tabs = box.querySelectorAll(".tabs button"), panels = box.querySelectorAll(".tabpanel");
      tabs.forEach((t, i) => t.addEventListener("click", () => {
        tabs.forEach((x, j) => x.setAttribute("aria-selected", i === j));
        panels.forEach((p, j) => p.hidden = i !== j);
      }));
    });
    document.querySelectorAll("a[data-tracker]").forEach(a => a.href = TRACKER_URL);
  }

  function boot() { shell(); helpers(); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot); else boot();
  window.CIP.refresh = helpers;
})();
