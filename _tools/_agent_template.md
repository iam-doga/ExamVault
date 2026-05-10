# Subtype-file rewrite template (READ FIRST)

You're integrating verified bank-exam practice content into ExamVault subtype files for **IRDAI Phase 1 quant prep**. Target: officer-level (IBPS PO / SBI PO / RBI Phase 1 / IRDAI calibration).

## Hard rules

1. **Quality > volume.** Better 30 problems with sharp shortcuts than 75 with weak teaching.
2. **Honest provenance always.** Verified problems from JSONL get `(GUIDELY msg<id>: <pdf_label>)`. Authored problems get `(Authored — calibrated to <subtype>)`.
3. **No DI-table-dependent problems.** If question references a chart/graph not present in markdown, skip it.
4. **Answer keys must include 1-line solution using the shortcut**, not just the letter.
5. **No SSC content.** If a verified problem cites SSC, drop it.
6. The user is a derivatives trader, not a student. Skip academic explanation. Lead with the trick.

## File template

```markdown
---
topic: <Title>
subtype: <Subtype name>
priority: high|medium|low
status: not_started
last_session: 
total_attempted: 0
correct_count: 0
avg_time_seconds: <approx-target>
created: 2026-05-10
verified: 2026-05-10
verified_problems: <count>
verified_full_records: <count where answer letter parsed>
verified_sources: GUIDELY PDfs - 2026 - FREE | Authored — calibrated
---

# <Subtype Title>

> **Parent:** [[_index|<topic>]] | **Time target:** ~<XX> sec/problem
> **Frequency:** <weight in IRDAI / IBPS PO>
> **Difficulty:** Easy → Moderate → Hard

## Status checklist
- [ ] Concept read
- [ ] 5 worked examples solved
- [ ] Easy tier — Score: __ / __
- [ ] Moderate tier — Score: __ / __
- [ ] Hard tier — Score: __ / __
- [ ] **Subtype mastered** (≥85% accuracy in target time)

## The shortcut

**[KEY MOVE in bold].** [1-3 sentence concrete description. Lead with the mechanical trick, not theory. Mention 30-second mental method.]

**Pattern recognition:** [When to spot this subtype in an exam — specific keywords/structure to look for.]

**Reflexes to memorize:** [1-3 numerical anchors — formulas, fraction-decimal pairs, or specific tricks.]

## Worked examples (5)

> [!example] Example 1 (Easy)
> [Problem statement, 1-2 lines]
>
> [Shortcut step 1] → [step 2] → **[answer with units]**

[5 examples ramped Easy → Moderate → Hard, each demonstrating THE shortcut explicitly]

## Verified practice — Easy tier (N)

> [!practice]- Click to expand — Prelims-level problems
> 1. <question, ≤380 chars>  
>     (a) opt1  (b) opt2  (c) opt3  (d) opt4  (e) opt5  *(GUIDELY msg<id>: <pdf_label>)*
>
> 2. ...

[Up to 25 problems from JSONL where pdf_file contains "prelims". If empty, write 5-10 AUTHORED prelims-calibrated problems with `*(Authored — calibrated)*`.]

## Verified practice — Moderate tier (N)

> [!practice]- Click to expand — Topic-Wise Bundle / Mid-difficulty
> [problems from JSONL where pdf_file is generic "Based_On_*" or "Topic-Wise" or no Prelims/Mains hint]

## Verified practice — Hard tier (N)

> [!practice]- Click to expand — Mains-level (over-train)
> [problems from JSONL where pdf_file contains "mains"]

## Answer key

> [!success]- Click to reveal
> 1. **<letter>** — <one-line solution using the shortcut>
> 2. ...

## Common traps

1. **<trap name>** — <why it bites + how to avoid>
[3-5 traps. Preserve user's existing where present, augment with new.]

## Verified sources

[List channels + msg_ids used.]
- GUIDELY PDfs - 2026 - FREE: msg<id1>, msg<id2>, ... (or "Authored — calibrated for <subtype>")
```

## Tiering rules

- pdf_file contains "prelims" → Easy tier
- pdf_file contains "mains" → Hard tier
- otherwise → Moderate tier
- Cap each tier at 25 problems
- If a tier is empty in the verified pool, you can:
  - Promote moderate problems to easy if needed (rare)
  - Write 5-10 authored problems for that tier with `*(Authored — calibrated)*`

## Empty-pool subtypes (no JSONL)

If `~/ExamVault/_tools/tg_staging/classified/<topic>/<subtype>.jsonl` doesn't exist:
1. Read the existing .md file for context (shortcut, worked examples there)
2. Write 10-15 AUTHORED practice problems calibrated to IRDAI/IBPS PO level (NOT SSC level)
3. Distribute roughly: 4 easy, 6 moderate, 4 hard
4. Provenance: `*(Authored — calibrated to <subtype>)*`
5. Sharp shortcut + 5 worked examples remain MANDATORY

## Question text cleanup

Verified JSONL problems often have:
- Trailing `…` truncation — strip if you can reconstruct from the source PDF, otherwise keep
- "Ratio and Proportion Based On Share Set-1" prefix bleeding from PDF section headers — STRIP these
- ﬁ/ﬀ ligatures — replace with fi/ff
- Multi-line questions — collapse to single line

## What to PRESERVE from existing file

- Frontmatter (update verified_* fields)
- Header line + parent link line
- The shortcut and worked examples — IF they're already sharp, KEEP them. If weak, REPLACE with template-quality content.
- Common traps section — preserve unless empty/weak

## Output

Use Edit tool (or Write if more than 90% changes) to update each .md file in your assigned scope. Do NOT create new files. Do NOT delete files.

When done, write a one-line summary to: `~/ExamVault/_tools/tg_staging/classified/_agent_<topic_codes>_done.txt` listing files rewritten + their problem counts.
