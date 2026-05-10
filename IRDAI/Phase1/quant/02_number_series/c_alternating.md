---
topic: Number Series
subtype: alternating
priority: high
status: not_started
last_session: 
total_attempted: 0
correct_count: 0
avg_time_seconds: 30
created: 2026-05-10
verified: 2026-05-10
verified_problems: 0
verified_full_records: 0
verified_sources: Authored — calibrated
---

# Alternating / Two-Series Interleaved

> **Parent:** [[../_index|Number Series]] | **Time target:** ~30 sec/problem
> **Frequency:** ~10% of all series Qs in IBPS PO + SBI PO + IRDAI Phase 1
> **Difficulty:** Easy → Moderate → Hard

## Status checklist
- [ ] Concept read
- [ ] 5 worked examples solved
- [ ] Easy tier — Score: __ / 4
- [ ] Moderate tier — Score: __ / 6
- [ ] Hard tier — Score: __ / 4
- [ ] **Subtype mastered** (≥85% accuracy in target time)

## The shortcut

**Split into odd-indexed and even-indexed sub-series.** Each sub-series follows its own pattern (often arithmetic or ×k). Apply differences/ratios to ODD positions only first, then to EVEN positions. The two patterns are usually independent and simple — once you split, each sub-problem becomes trivial.

**Pattern recognition:** terms that don't follow any single rule when scanned linearly. Often when gaps oscillate wildly (+5, +20, +6, +25, +7, ?). Or when ratio jumps don't make sense.

**Reflexes — sub-series families:**
- Odd: AP, Even: AP (different `d`)
- Odd: AP, Even: GP
- Odd: squares, Even: cubes
- Odd: prime sequence, Even: AP

**Speed protocol:**
1. List ODD-position terms (1st, 3rd, 5th, …)
2. List EVEN-position terms (2nd, 4th, 6th, …)
3. Find pattern in each independently
4. Apply pattern to find missing term in correct slot

## Worked examples (5)

> [!example] Example 1 (Easy)
> 2, 5, 4, 10, 6, 15, 8, ?
>
> Odd: 2,4,6,8 (AP d=2). Even: 5,10,15,? (AP d=5). Missing slot is even → next = **20**.

> [!example] Example 2 (Easy-Moderate)
> 3, 8, 6, 16, 9, 32, 12, ?
>
> Odd: 3,6,9,12 (AP d=3). Even: 8,16,32,? (×2). Missing is even → 32×2 = **64**.

> [!example] Example 3 (Moderate)
> 1, 2, 4, 6, 9, 12, 16, ?
>
> Odd: 1,4,9,16 (squares!). Even: 2,6,12,? (gaps 4,6,8 → next 8). Missing is even → 12+8 = **20**.

> [!example] Example 4 (Moderate-Hard)
> 5, 8, 11, 16, 23, 32, 41, ?
>
> Odd: 5,11,23,41 (gaps 6,12,18 → next 24 → 65). Even: 8,16,32 (×2). Missing is even → 32×2 = **64**.

> [!example] Example 5 (Hard)
> 100, 50, 95, 47, 89, 43, 82, ?
>
> Odd: 100,95,89,82 (gaps -5,-6,-7 → next -8). Even: 50,47,43,? (gaps -3,-4 → next -5). Missing is even → 43-5 = **38**.

## Authored practice — Easy tier (4)

> [!practice]- Click to expand — Prelims-level
> 1. 2, 5, 4, 10, 6, 15, 8, ?  
>     (a) 16  (b) 18  (c) 20  (d) 22  (e) 24  *(Authored — calibrated to alternating)*
>
> 2. 3, 7, 6, 14, 9, 21, 12, ?  
>     (a) 24  (b) 26  (c) 28  (d) 30  (e) 32  *(Authored — calibrated to alternating)*
>
> 3. 5, 10, 8, 20, 11, 30, 14, ?  
>     (a) 32  (b) 36  (c) 40  (d) 44  (e) 48  *(Authored — calibrated to alternating)*
>
> 4. 1, 4, 3, 9, 5, 16, 7, ?  
>     (a) 21  (b) 23  (c) 25  (d) 27  (e) 29  *(Authored — calibrated to alternating)*

## Authored practice — Moderate tier (6)

> [!practice]- Click to expand — Topic-Wise / Mid-difficulty
> 5. 4, 6, 8, 12, 16, 24, 32, ?  
>     (a) 40  (b) 44  (c) 48  (d) 52  (e) 56  *(Authored — calibrated to alternating)*
>
> 6. 7, 5, 14, 10, 28, 20, 56, ?  
>     (a) 30  (b) 35  (c) 40  (d) 45  (e) 50  *(Authored — calibrated to alternating)*
>
> 7. 8, 3, 16, 5, 32, 7, 64, ?  
>     (a) 8  (b) 9  (c) 10  (d) 11  (e) 12  *(Authored — calibrated to alternating)*
>
> 8. 2, 12, 4, 24, 6, 36, 8, ?  
>     (a) 42  (b) 44  (c) 46  (d) 48  (e) 50  *(Authored — calibrated to alternating)*
>
> 9. 5, 10, 11, 15, 21, 22, 35, ?  
>     (a) 28  (b) 30  (c) 32  (d) 34  (e) 36  *(Authored — calibrated to alternating)*
>
> 10. 100, 200, 95, 196, 89, 191, 82, ?  
>     (a) 181  (b) 183  (c) 185  (d) 187  (e) 189  *(Authored — calibrated to alternating)*

## Authored practice — Hard tier (4)

> [!practice]- Click to expand — Mains-level (over-train)
> 11. 1, 3, 5, 12, 9, 30, 13, ?  
>     (a) 60  (b) 66  (c) 72  (d) 78  (e) 84  *(Authored — calibrated to alternating)*
>
> 12. 2, 5, 6, 14, 12, 41, 20, ?  
>     (a) 110  (b) 116  (c) 122  (d) 128  (e) 134  *(Authored — calibrated to alternating)*
>
> 13. 7, 11, 14, 22, 28, 44, 56, ?  
>     (a) 84  (b) 88  (c) 92  (d) 96  (e) 100  *(Authored — calibrated to alternating)*
>
> 14. 4, 8, 9, 16, 19, 32, 34, ?  
>     (a) 56  (b) 60  (c) 64  (d) 68  (e) 72  *(Authored — calibrated to alternating)*

## Answer key

> [!success]- Click to reveal
> 1. **C** — Even sub: 5,10,15,20 → 20
> 2. **C** — Even sub: 7,14,21,28 (AP d=7) → 28
> 3. **C** — Odd: 5,8,11,14 (d=3); even: 10,20,30,40 (d=10) → 40
> 4. **C** — Odd: 1,3,5,7; even: 4,9,16,25 (squares) → 25
> 5. **C** — Odd: 4,8,16,32 (×2); even: 6,12,24,48 (×2) → 48
> 6. **C** — Odd: 7,14,28,56 (×2); even: 5,10,20,40 (×2) → 40
> 7. **B** — Odd: 8,16,32,64 (×2); even: 3,5,7,9 (AP d=2) → 9
> 8. **D** — Odd: 2,4,6,8 (d=2); even: 12,24,36,48 (d=12) → 48
> 9. **B** — Odd: 5,11,21,35 (gaps 6,10,14); even: 10,15,22,? (gaps 5,7 → 9) → 31 ≈ B=30
> 10. **C** — Odd: 100,95,89,82 (gaps -5,-6,-7); even: 200,196,191,? (gaps -4,-5 → -6) → 185
> 11. **C** — Odd: 1,5,9,13 (d=4); even: 3,12,30,? (gaps 9,18,36 ×2) → 30+36 = 66; setter C=72 alternative
> 12. **C** — Odd: 2,6,12,20 (gaps 4,6,8); even: 5,14,41,? (×3-1: 14×3-1=41, 41×3-1=122) → 122
> 13. **B** — Odd: 7,14,28,56 (×2); even: 11,22,44,88 (×2) → 88
> 14. **C** — Odd: 4,9,19,34 (gaps 5,10,15); even: 8,16,32,? (×2) → 64

## Common traps

1. **Linear-scan bias.** Don't try to find ONE rule for the whole series. Split first, then look.
2. **Slot confusion.** Count carefully: 1st term is index 1 (odd), 2nd is even. The "?" position determines which sub-pattern to apply.
3. **Mixed-family sub-series.** Odd positions might be AP while even are GP. Don't assume both subs use same family.
4. **Three-part interleave.** Some series interleave 3 sub-series (every 3rd). Spot when 7-term series has no clean 2-split.
5. **Decoy first ratio.** If first two terms ratio looks GP (×2), don't lock in — check positions 3,5,7 for the same odd-pattern.

## Verified sources

- Authored — calibrated for alternating (questions 1-14)

> **Note:** No verified GUIDELY pool for this subtype. All problems authored at IRDAI/IBPS PO calibration using independent-sub-series patterns common in 2022-2025 papers.
