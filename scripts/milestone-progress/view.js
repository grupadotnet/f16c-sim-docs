const opts = input || {};
const mode = opts.mode || "dashboard";
const targetId = opts.id || null;
const lang = opts.lang === "pl" ? "pl" : "en";

const doc = dv.container.ownerDocument || document;
const page = dv.current();

const I18N = {
  en: {
    overallTitle: "Overall Wiring Progress (M0–M5)",
    gates: [
      { id: "flight", label: "First Flight (M0–M1)", ids: ["M0", "M1"] },
      { id: "coldstart", label: "Cold Start & Nav (M0–M2)", ids: ["M0", "M1", "M2"] },
      { id: "combat", label: "Combat Ready (M0–M3)", ids: ["M0", "M1", "M2", "M3"] }
    ],
    milestones: {
      M0: "Power, PC & Infrastructure",
      M1: "Minimum Viable Flight",
      M2: "Cold-Start, Avionics & Nav",
      M3: "Combat, Sensors & HOTAS",
      M4: "Polish, Lighting & Sim Ops",
      M5: "Backups & Preflight Tests"
    },
    footer: "Counts leaf wiring check tasks across M0–M5 (M6 Out of Scope is excluded). Updates live as checkboxes change.",
    missingMilestone: (id) => `Milestone ${id} not found.`
  },
  pl: {
    overallTitle: "Ogólny postęp okablowania (M0–M5)",
    gates: [
      { id: "flight", label: "Pierwszy lot (M0–M1)", ids: ["M0", "M1"] },
      { id: "coldstart", label: "Cold-Start i nawigacja (M0–M2)", ids: ["M0", "M1", "M2"] },
      { id: "combat", label: "Gotowość bojowa (M0–M3)", ids: ["M0", "M1", "M2", "M3"] }
    ],
    milestones: {
      M0: "Zasilanie, PC i infrastruktura",
      M1: "Minimum do lotu",
      M2: "Cold-Start, awionika i nawigacja",
      M3: "Walka, sensory i HOTAS",
      M4: "Wykończenie, oświetlenie i sim",
      M5: "Systemy zapasowe i testy"
    },
    footer: "Zlicza pojedyncze zadania okablowania w M0–M5 (M6 Poza zakresem jest wyłączony). Aktualizuje się na żywo.",
    missingMilestone: (id) => `Nie znaleziono kamienia milowego ${id}.`
  }
};

const t = I18N[lang];
const MILESTONE_ORDER = ["M0", "M1", "M2", "M3", "M4", "M5"];

function el(tag, className, text) {
  const node = doc.createElement(tag);
  if (className) node.className = className;
  if (text !== undefined && text !== null) node.textContent = text;
  return node;
}

function makeStat(done, total, includeCheck) {
  const pct = total > 0 ? Math.round((done / total) * 100) : 0;
  const complete = total > 0 && done === total;
  const stat = el("span", "f16-prog-stat" + (complete ? " is-complete" : ""));
  const strong = el("strong", null, `${pct}%`);
  stat.appendChild(strong);
  const suffix = complete && includeCheck ? ` (${done}/${total}) ✓` : ` (${done}/${total})`;
  stat.appendChild(doc.createTextNode(suffix));
  return stat;
}

function makeTrack(done, total, sizeClass) {
  const track = el("div", `f16-prog-track ${sizeClass}`);
  const fill = el("div", "f16-prog-fill" + (total > 0 && done === total ? " is-complete" : ""));
  const widthPct = total > 0 ? (done / total) * 100 : 0;
  fill.style.width = `${widthPct}%`;
  if (done > 0) {
    fill.style.minWidth = "4px";
  }
  track.appendChild(fill);
  return track;
}

async function getH2Headings() {
  const tFile = dv.app?.vault?.getAbstractFileByPath?.(page.file.path);
  const cache = tFile ? dv.app?.metadataCache?.getFileCache?.(tFile) : null;
  if (cache && Array.isArray(cache.headings) && cache.headings.length > 0) {
    return cache.headings
      .filter((h) => h.level === 2 && h.position && h.position.start)
      .map((h) => ({ line: h.position.start.line, heading: h.heading }))
      .sort((a, b) => a.line - b.line);
  }
  const raw = await dv.io.load(page.file.path);
  const lines = raw.split(/\r?\n/);
  const out = [];
  let inFence = false;
  for (let i = 0; i < lines.length; i++) {
    const line = lines[i];
    if (/^\s*```/.test(line)) {
      inFence = !inFence;
      continue;
    }
    if (inFence) continue;
    const m = /^##\s+(.+?)\s*$/.exec(line);
    if (m) {
      out.push({ line: i, heading: m[1] });
    }
  }
  return out;
}

const h2Headings = await getH2Headings();
const milestoneMap = {};
for (let i = 0; i < h2Headings.length; i++) {
  const h = h2Headings[i];
  const match = /\((M[0-5])\)/.exec(h.heading);
  if (!match) continue;
  const id = match[1];
  const nextH2 = h2Headings[i + 1];
  milestoneMap[id] = {
    id,
    heading: h.heading,
    shortLabel: t.milestones[id] || id,
    startLine: h.line,
    endLine: nextH2 ? nextH2.line : Infinity,
    done: 0,
    total: 0
  };
}

const rawTasks = page.file.tasks
  ? (typeof page.file.tasks.array === "function" ? page.file.tasks.array() : Array.from(page.file.tasks))
  : [];

const parentLines = new Set();
for (const task of rawTasks) {
  if (task.parent !== undefined && task.parent !== null) {
    parentLines.add(task.parent);
  }
}

const leafTasks = rawTasks.filter((task) => {
  if (parentLines.has(task.line)) return false;
  if (task.children && Array.from(task.children).some((c) => c.task)) return false;
  return true;
});

for (const task of leafTasks) {
  for (const id of MILESTONE_ORDER) {
    const m = milestoneMap[id];
    if (!m) continue;
    if (task.line > m.startLine && task.line < m.endLine) {
      m.total += 1;
      if (task.completed) m.done += 1;
      break;
    }
  }
}

// Preserve Dataview's injected <style> element; only clear prior rendered roots.
const existingRoots = dv.container.querySelectorAll(":scope > .f16-prog-root");
for (const node of existingRoots) {
  node.remove();
}

const root = el("div", "f16-prog-root");

if (mode === "milestone") {
  const m = milestoneMap[targetId];
  if (!m) {
    root.appendChild(el("div", "f16-prog-inline", t.missingMilestone(targetId)));
  } else {
    const complete = m.total > 0 && m.done === m.total;
    const inline = el("div", "f16-prog-inline");
    inline.appendChild(el("span", "f16-prog-badge" + (complete ? " is-complete" : ""), m.id));
    inline.appendChild(el("span", "f16-prog-inline-label", m.shortLabel));
    inline.appendChild(makeTrack(m.done, m.total, "is-inline"));
    inline.appendChild(makeStat(m.done, m.total, true));
    root.appendChild(inline);
  }
} else {
  const card = el("div", "f16-prog-card");

  let overallDone = 0;
  let overallTotal = 0;
  for (const id of MILESTONE_ORDER) {
    const m = milestoneMap[id];
    if (!m) continue;
    overallDone += m.done;
    overallTotal += m.total;
  }

  const header = el("div", "f16-prog-header");
  header.appendChild(el("span", "f16-prog-title", t.overallTitle));
  header.appendChild(makeStat(overallDone, overallTotal, true));
  card.appendChild(header);
  card.appendChild(makeTrack(overallDone, overallTotal, "is-lg"));

  const gatesGrid = el("div", "f16-prog-gates");
  for (const gate of t.gates) {
    let gDone = 0;
    let gTotal = 0;
    for (const id of gate.ids) {
      const m = milestoneMap[id];
      if (!m) continue;
      gDone += m.done;
      gTotal += m.total;
    }
    const gBox = el("div", "f16-prog-gate");
    const gTop = el("div", "f16-prog-gate-top");
    gTop.appendChild(el("span", "f16-prog-gate-name", gate.label));
    gTop.appendChild(makeStat(gDone, gTotal, false));
    gBox.appendChild(gTop);
    gBox.appendChild(makeTrack(gDone, gTotal, "is-sm"));
    gatesGrid.appendChild(gBox);
  }
  card.appendChild(gatesGrid);

  const list = el("div", "f16-prog-list");
  for (const id of MILESTONE_ORDER) {
    const m = milestoneMap[id];
    if (!m) continue;
    const complete = m.total > 0 && m.done === m.total;
    const row = el("div", "f16-prog-row");
    row.appendChild(el("span", "f16-prog-badge" + (complete ? " is-complete" : ""), m.id));

    const labelWrap = el("span", "f16-prog-label");
    const link = el("a", "internal-link", m.shortLabel);
    const href = `${page.file.name}#${m.heading}`;
    link.setAttribute("data-href", href);
    link.setAttribute("href", href);
    labelWrap.appendChild(link);
    row.appendChild(labelWrap);

    row.appendChild(makeTrack(m.done, m.total, "is-md"));
    row.appendChild(makeStat(m.done, m.total, true));
    list.appendChild(row);
  }
  card.appendChild(list);
  card.appendChild(el("div", "f16-prog-footer", t.footer));
  root.appendChild(card);
}

dv.container.appendChild(root);
