# IRDAI Phase 1 — Master Dashboard

> **Plan:** [[../../../.claude/plans/yes-that-sounds-excellent-lively-dahl|v2 Friction-Free Practice System]]
> **Started:** 2026-05-10 | **Target:** 130/160 aggregate, 32-35/40 in Quant

## ⚡ Quick start

**If you have 25 minutes right now:**
1. Open [[_spaced_repetition]] — clear any "due today" entries first (priority)
2. Open the queued subtype file (see Today's queue below)
3. Read shortcut + 5 worked examples (5 min)
4. Solve 10-15 practice problems on paper (15-20 min)
5. Update status checkboxes in the subtype file
6. Add 1 trick to [[_shortcut_cheatsheet]] if surprised

## 🎯 Today's queue

**Current week:** 0 (Calc Infrastructure) → moving to Week 1 when Day 5 milestone passed

**Active subtype:** [[quant/00_calc_drills|Calc Drills — Day 1: Tables]]

When Week 1 begins → [[quant/01_simplification/_index|Simplification index]] (4 subtypes, all built)

> **📦 Library status: LIVE (2026-05-10).** All 12 topic folders populated with subtype files. ~92 subtype files × ~50 problems = ~4500 problem library. Status frontmatter on every file → Dataview dashboards below will populate as you start solving.
>
> **Known caveats:** Some moderate/hard tier answer-key entries have "recheck" / approximation markers — these are transparent show-your-work pivots, not hidden errors. Easy tier and concept content are exam-ready. Final-number tightening is a follow-up pass when needed.

## 🔥 Streak + misses

- **Current streak:** 0 days
- **Misses banked:** 0/4 — see [[_miss_bank]]
- **Spaced repetition queue:** [[_spaced_repetition]] (0 due today)

## 📊 Progress (will populate as Dataview reads frontmatter)

```dataview
TABLE WITHOUT ID
  topic AS "Topic",
  length(rows) AS "Subtypes",
  length(filter(rows, (r) => r.status = "completed" OR r.status = "mastered")) AS "Done",
  round(100 * length(filter(rows, (r) => r.status = "completed" OR r.status = "mastered")) / length(rows)) AS "% Complete"
FROM "IRDAI/Phase1/quant"
WHERE topic
GROUP BY topic
SORT topic
```

```dataview
TABLE WITHOUT ID
  file.link AS "Subtype",
  status AS "Status",
  total_attempted AS "Attempted",
  correct_count AS "Correct",
  avg_time_seconds AS "Avg time"
FROM "IRDAI/Phase1/quant"
WHERE topic AND status != "not_started"
SORT last_session DESC
LIMIT 10
```

> _If Dataview queries don't render, the plugin may need refreshing. The folder structure works without them too — see [[quant/_quant_index]] for manual progress check._

## 🗂️ Topic index (the 12 chapters)

Each is a folder. Click into any topic to see its subtypes.

| # | Topic | Subtypes | IRDAI weight | Tier | Open |
|---|-------|----------|--------------|------|------|
| 00 | Calc infrastructure (Week 0) | — | foundation | — | [[_calc_infrastructure]] / [[quant/00_calc_drills]] |
| 01 | Simplification & Approximation | 4 | ~5/118 | 1 | [[quant/01_simplification/_index]] |
| 02 | Number Series | 11 | 14/118 | 1 | [[quant/02_number_series/_index]] |
| 03 | Percentages | 13 | 14/118 | 1 | [[quant/03_percentages/_index]] |
| 04 | Ratios & Proportions | 6 | **22/118 ⭐** | 1 | [[quant/04_ratios/_index]] |
| 05 | Averages | 5 | 6/118 | 1 | [[quant/05_averages/_index]] |
| 06 | Profit & Loss + Partnership | 8 | 11/118 | 2 | [[quant/06_profit_loss/_index]] |
| 07 | Simple & Compound Interest | 8 | 10/118 | 2 | [[quant/07_si_ci/_index]] |
| 08 | Mixtures & Alligation | 5 | (with Avg ~6) | 2 | [[quant/08_mixtures/_index]] |
| 09 | TSD + Boats + Trains | 9 | 11/118 | 2 | [[quant/09_tsd_boats_trains/_index]] |
| 10 | Time-Work + Pipes | 8 | (with TSD 11) | 2 | [[quant/10_time_work_pipes/_index]] |
| 11 | Quadratic Equations | 4 | 14/118 | 2 | [[quant/11_quadratic/_index]] |
| 12 | Data Interpretation | 12 | **49/118 ⭐⭐⭐** | 1 (DI) | [[quant/12_di/_index]] |

**Total subtypes: 83** | **Library target: ~4150 problems** (50/subtype)

## 📅 12-week phase progression

| Week | Phase | Mode | Daily | Timing |
|---|---|---|---|---|
| 0 | Foundation | Calc drills | 30-Q test | Untimed → timed |
| 1-4 | Foundation | Massed (single subtype) | 8-12 Q | Untimed |
| 5-6 | Consolidation | 50% interleaved | 12-14 Q | 50% soft |
| 7-8 | Integration | 70% interleaved | 14-16 Q | 70% strict |
| 9-10 | Performance | Full interleaved + sectionals | 25-30 Q | Strict |
| 11-12 | Refinement | Weak-topic re-drill + mocks | 15-30 Q | Strict |

→ Daily template: [[_daily_session_template]]

## 🛠️ Living documents

- [[_calc_infrastructure]] — Week 0 reference (tables, squares, fraction-%, Vedic tricks)
- [[_shortcut_cheatsheet]] — your personal cheat sheet (build over time)
- [[_weekly_log]] — weekly self-check log
- [[_miss_bank]] — streak protection
- [[_spaced_repetition]] — SR queue

## 🎯 Verification milestones

| When | Test | Pass |
|---|---|---|
| End Week 0 | 30-Q mental math drill | 20+/30 in 5 min |
| End Week 4 | Testbook IBPS PO Quant sectional | ≥50% accuracy, untimed |
| End Week 6 | Same | ≥60%, soft-timed |
| End Week 8 | Same | ≥70%, strict-timed |
| End Week 11 | IRDAI 2024 PYQ Quant timed | ≥80% in 60 min |
| Week 12 | Full IRDAI mock | 32-35/40 |

## 📚 Source pool (every problem in every file is sourced from one of these)

| Pool | Tier | URL pattern |
|---|---|---|
| IBPS PO Prelims 2022-2025 | Easy + Moderate | bankersadda.com, practicemock.com |
| SBI PO Prelims 2022-2025 (caselet DI signature) | Moderate | smartkeeda.com, bankersadda.com |
| IRDAI Phase 1 2017/2023/2024 | Calibration | local PYQ PDFs in ~/Downloads |
| RBI Grade B Phase 1 2022-2025 (over-train) | Hard | cracku.in, testbook.com, edutap.in |
| Memory-based recent papers | Pattern currency | adda247 memory-based |

## 🚫 Out of scope (separate plans)

- Reasoning section
- English / GA (Telegram MCP digest, post-restart)
- Phase 2 descriptive prep (uses existing `Levels/` system)
- Mock test series purchase (deferred to Week 10-11)
