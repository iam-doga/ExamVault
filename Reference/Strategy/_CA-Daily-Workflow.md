---
type: workflow
purpose: Self-running daily Current Affairs ritual — works after Claude access ends June 1
---

# Daily CA Workflow

> One page. Three sections. No procedure longer than 7 steps. Open Dashboard → do the boxed thing → close.

---

## Section 1 — Daily 5-min PDF drop (only when a new monthly compilation drops)

**Trigger:** Once a month, when the new BankersAdda Hindu Review or CareerPower monthly is published.

- [ ] Download PDF to `/tmp/ca_pdfs/<source>-<month>-2026.pdf`
- [ ] Run: `pdftotext -layout /tmp/ca_pdfs/<source>-<month>-2026.pdf /tmp/ca_extracted/<source>-<month>-2026.txt`
- [ ] Open the .txt file, skim sections (Banking, Insurance, Schemes, International, Awards, Sports, Days)
- [ ] Note the 20-25 highest-yield facts (the ones with specific numbers / dates / names)
- [ ] If Claude is available: paste extracted file path + ask "build a 25-MCQ Phase 1 CA level for <month> from this PDF"
- [ ] If Claude is NOT available: copy `_templates/Level.md`, manually convert 25 facts into MCQs using existing CA-* levels as pattern reference

---

## Section 2 — Daily 25-min level (do every day in May–July 2026)

**Trigger:** Open ExamVault. Dashboard auto-loads.

- [ ] Read "Today's Level" widget — Phase 1 CA mode auto-active during May 1 – July 31 2026
- [ ] Click "Open level →"
- [ ] Read briefing (~3 min)
- [ ] Set 25-min timer
- [ ] Attempt the 25 MCQs (use 30-40-30 rule: 30% easy attempt all, 40% medium attempt with care, 30% hard skip unless you can eliminate 2 options)
- [ ] Reveal answer key, score yourself
- [ ] Drag the score slider to your accuracy band, toggle Completed
- [ ] Done. Close the file.

**Total: 25-30 min. Daily streak counts on Dashboard.**

---

## Section 3 — Weekly 30-min Sunday boss

**Trigger:** Sunday evening, before next week's grind.

- [ ] Pick a boss level you haven't done from CA-038 to CA-045
- [ ] Set 50-min timer (for monthly/topic bosses, 50 MCQs) or 90-min timer (for final sim, 100 MCQs)
- [ ] Attempt under exam conditions — no peeking at answer key, no Google
- [ ] Score: net = correct − 0.25 × wrong
- [ ] If net < 35% — that area is your weak band; revisit the contributing CA levels next week
- [ ] If net ≥ 50% — you're tracking for a sectional cutoff clear

---

## Three rules

1. **No skipping daily.** Even on bad days, do one CA level (25 min). The streak matters more than the score.
2. **No multi-tasking the timer.** When the timer is running, the only thing happening is the MCQ attempt.
3. **Revisit wrong answers, not right ones.** Every Sunday, review the wrong-answer pile from the week. Re-attempt those facts as a 10-MCQ self-quiz.

---

## What to do when Claude access ends (June 1, 2026)

The system is self-running. You don't need Claude to:
- Attempt levels (just open the .md file in Obsidian)
- Score yourself (Meta Bind slider works)
- Build new monthly levels (use `_templates/Level.md` + existing CA-* patterns as reference)
- Grade your descriptive answers (use the model-answer reveal + 5-checkbox self-score)

You DO want Claude back for:
- Monthly capsule conversion (~1 hr saves you 4-5 hrs of manual MCQ writing)
- Grading descriptive answers if you want a second-opinion check
- Boss-level synthesis when you've done 5+ months of compilations

If extending Claude past June 1 is feasible, lean toward keeping it for May-Jul (Phase 1 grind window) at minimum.

---

## Sources to keep monitoring (free, monthly)

- BankersAdda Hindu Review monthly: https://www.bankersadda.com/the-hindu-review-(month)-2026-download-monthly-pdf/
- CareerPower current affairs: https://www.careerpower.in/current-affairs.html
- Adda247 monthly: https://currentaffairs.adda247.com/monthly-current-affairs-pdf/
- IRDAI circulars: https://irdai.gov.in/circulars
- PIB E-Booklets: https://www.pib.gov.in/ViewAllEbooklet.aspx?reg=3&lang=2

For RBI/banking-specific current: Anuj Jindal's free YouTube "RBI 247" + "PIB 247" series.

For interview-prep current (October+ 2026): SEBI Bulletin, IRDAI Annual Report 2025-26 (when published), Economic Survey 2026.
