---
type: dashboard
cssclasses: [dashboard]
---

# ExamVault

```meta-bind-button
label: ▶ Open Today's Level
style: primary
class: start-pill
id: open-today
hidden: false
actions:
  - type: command
    command: switcher:open
```

---

## Streak & XP

```dataviewjs
const pages = dv.pages('"Levels"').where(p => p.level && typeof p.level === "number");
const completed = pages.where(p => p.completed === true);
const totalXP = completed.array().reduce((s, p) => s + (p.xp || 0), 0);
const targetXP = pages.array().reduce((s, p) => s + (p.xp || 0), 0);
const pct = targetXP ? Math.round((totalXP / targetXP) * 100) : 0;

// Streak: count distinct days in last 30 with any completion
const today = dv.date("today");
const dates = completed.array()
  .map(p => p.date_completed)
  .filter(d => d)
  .map(d => dv.date(d).toFormat("yyyy-LL-dd"));
const uniq = [...new Set(dates)];

let streak = 0;
let cursor = today;
while (uniq.includes(cursor.toFormat("yyyy-LL-dd"))) {
  streak += 1;
  cursor = cursor.minus({ days: 1 });
}

dv.paragraph(`🔥 **${streak}-day streak**  ·  **${totalXP} / ${targetXP} XP**  ·  ${completed.length} / ${pages.length} levels cleared`);
dv.el("div", "", { cls: "xp-bar" }).innerHTML = `<span class="xp-bar-fill" style="width:${pct}%"></span>`;
```

---

## Today's Level

```dataviewjs
const pages = dv.pages('"Levels"').where(p => p.level && typeof p.level === "number");
const today = dv.date("today");

// Phase-aware priority: during May 1 – July 31 2026, prefer Phase 1 CA levels (module: ca)
const phase1Window = today >= dv.date("2026-05-01") && today <= dv.date("2026-07-31");
const caQueue = pages.where(p => p.module === "ca" && !p.completed).sort(p => p.level, "asc");
const descQueue = pages.where(p => (p.module === "descriptive" || !p.module) && !p.completed).sort(p => p.level, "asc");

const next = phase1Window
  ? (caQueue.first() || descQueue.first())
  : (descQueue.first() || caQueue.first());

if (!next) {
  dv.paragraph("🎉 **All 180 levels complete (135 Phase 2 + 45 Phase 1 CA).** Time to sit the exam.");
} else {
  const stars = "★".repeat(next.difficulty || 1) + "☆".repeat(5 - (next.difficulty || 1));
  const bossTag = next.boss ? "  · 🏆 BOSS" : "";
  const phaseTag = next.module === "ca" ? "  · 📰 Phase 1 CA" : "";
  dv.paragraph(`### Level ${next.level} · ${next.title}\n**${next.exam}** · ${stars} · ${next.xp} XP${bossTag}${phaseTag}`);
  dv.paragraph(`[Open level →](${next.file.path})`);
  if (phase1Window && next.module === "ca") {
    dv.paragraph("*Phase 1 prep mode active (May-Jul 2026 priority).*");
  }
}
```

---

## Phase 1 CA Mastery

```dataviewjs
const pages = dv.pages('"Levels"').where(p => p.level && typeof p.level === "number" && p.module === "ca");
const buckets = [
  { name: "Feb 2026 CA",      key: "2026-02" },
  { name: "Mar 2026 CA",      key: "2026-03" },
  { name: "Apr 2026 CA",      key: "2026-04" },
  { name: "Static GK + Computer", key: "static" },
  { name: "Boss / Sim",       key: "mixed" },
];
let html = "";
for (const b of buckets) {
  const subset = pages.where(p => p.month_covered === b.key);
  if (subset.length === 0) continue;
  const done = subset.where(p => p.completed === true).length;
  const pct = subset.length ? Math.round((done / subset.length) * 100) : 0;
  html += `<div class="mastery-row"><div class="mastery-label">${b.name}</div><div class="mastery-bar"><span class="mastery-fill" style="width:${pct}%"></span></div><div class="mastery-pct">${done}/${subset.length}</div></div>`;
}
const totalDone = pages.where(p => p.completed === true).length;
const totalCount = pages.length;
const totalPct = totalCount ? Math.round((totalDone / totalCount) * 100) : 0;
html = `<div class="mastery-row"><div class="mastery-label"><strong>Total Phase 1 CA</strong></div><div class="mastery-bar"><span class="mastery-fill" style="width:${totalPct}%"></span></div><div class="mastery-pct"><strong>${totalDone}/${totalCount}</strong></div></div>` + html;
dv.el("div", "", {}).innerHTML = html;
```

---

## Subject mastery (Phase 2 descriptive)

```dataviewjs
const subjects = ["Insurance", "ESI", "Management", "Finance", "Economics", "Commerce", "Costing", "CompanyLaw", "Agriculture", "Cross"];
const pages = dv.pages('"Levels"').where(p => p.level && typeof p.level === "number" && p.module !== "ca");

let html = "";
for (const s of subjects) {
  const subj = pages.where(p => p.subject === s);
  if (subj.length === 0) continue;
  const done = subj.where(p => p.completed === true).length;
  const pct = Math.round((done / subj.length) * 100);
  html += `<div class="mastery-row"><div class="mastery-label">${s}</div><div class="mastery-bar"><span class="mastery-fill" style="width:${pct}%"></span></div><div class="mastery-pct">${done}/${subj.length}</div></div>`;
}
dv.el("div", "", {}).innerHTML = html;
```

---

## Quick Actions

| Action | Where |
|--------|-------|
| 📚 Browse all levels | [[Levels]] |
| 📰 Phase 1 CA levels | [[Levels/CA-Phase1]] |
| 🃏 Flashcards | [[Practice/Flashcards/CA-2026\|CA-2026]] · [[Practice/Flashcards/Insurance\|Insurance]] · [[Practice/Flashcards/ESI\|ESI]] · [[Practice/Flashcards/Finance\|Finance]] · [[Practice/Flashcards/Management\|Management]] |
| 📅 Today's note | [[Current-Affairs]] |
| 🎯 IRDAI Predictions | [[Reference/PYQ/IRDAI-Predictions]] |
| 🧠 Selection Strategy | [[Reference/Strategy/_Selection-Strategy]] |
| 📊 Verified May-2026 facts | [[Reference/fact_verification_may2026]] |
| ⚙️ Daily CA Workflow | [[Reference/Strategy/_CA-Daily-Workflow]] |
| 🧮 Grading Workflow | [[Reference/Strategy/_Grading-Workflow]] |

---

## Level Roadmap

```dataview
TABLE WITHOUT ID
  ("Level " + level) AS Level,
  title AS Topic,
  subject AS Subject,
  ("★".repeat(difficulty) + "☆".repeat(5 - difficulty)) AS Stars,
  xp AS XP,
  choice(completed, "✓", "—") AS Done
FROM "Levels"
WHERE level
SORT level ASC
LIMIT 10
```

> Showing the next 10 levels. Phase 2 = 135 descriptive levels (1-135). Phase 1 CA = 45 MCQ levels (CA 1-45 in `Levels/CA-Phase1/`).

---

## Exam Countdown

| Exam | Notification | Phase 2 | OBC seats | Priority |
|---|---|---|---|---|
| **IRDAI Grade A** | May–Jul 2026 | ~3 mo after | ~6 | 🔴 most urgent |
| NABARD Grade A | Jul–Aug 2026 | Sep–Oct 2026 | ~12 | 🟡 high |
| SEBI Grade A | Oct–Nov 2026 | Dec 2026 | ~14 | 🟡 high |
| RBI Grade B | skipping 2026 | — | — | — |

---

## Per-module progress

```dataviewjs
const pages = dv.pages('"Levels"').where(p => p.level && typeof p.level === "number");
const buckets = [
  { name: "Phase 1 CA Module (1-45)",            filter: p => p.module === "ca" },
  { name: "Phase 2 · Month 1 Foundation (1-45)", filter: p => p.module === "descriptive" && p.level >= 1   && p.level <= 45  },
  { name: "Phase 2 · Month 2 Application (46-90)", filter: p => p.module === "descriptive" && p.level >= 46  && p.level <= 90  },
  { name: "Phase 2 · Month 3 Mastery (91-135)",  filter: p => p.module === "descriptive" && p.level >= 91  && p.level <= 135 },
];
let html = "";
for (const m of buckets) {
  const subset = pages.where(m.filter);
  const done = subset.where(p => p.completed === true).length;
  const pct = subset.length ? Math.round((done / subset.length) * 100) : 0;
  html += `<div class="mastery-row"><div class="mastery-label">${m.name}</div><div class="mastery-bar"><span class="mastery-fill" style="width:${pct}%"></span></div><div class="mastery-pct">${done}/${subset.length}</div></div>`;
}
dv.el("div", "", {}).innerHTML = html;
```

---

## Boss levels

```dataview
TABLE WITHOUT ID
  (choice(module = "ca", "P1-CA-", "P2-L") + level) AS ID,
  title AS Title,
  subject AS Subject,
  xp AS XP,
  choice(completed, "✓", "—") AS Done
FROM "Levels"
WHERE boss = true
SORT module DESC, level ASC
```

---

> *This dashboard auto-opens via the Homepage plugin. To install plugins, run **Settings → Community plugins → Browse**, then enable Style Settings, Homepage, Meta Bind. The CSS lives at `.obsidian/snippets/examvault.css` and is enabled in **Settings → Appearance**.*
