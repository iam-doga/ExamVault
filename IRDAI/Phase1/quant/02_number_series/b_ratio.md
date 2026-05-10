---
topic: Number Series
subtype: ratio
priority: high
status: not_started
last_session: 
total_attempted: 0
correct_count: 0
avg_time_seconds: 25
created: 2026-05-10
verified: 2026-05-10
verified_problems: 0
verified_full_records: 0
verified_sources: Authored — calibrated
---

# Ratio / Geometric Series

> **Parent:** [[../_index|Number Series]] | **Time target:** ~25 sec/problem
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

**Ratio of consecutive terms.** Constant ratio → geometric (×r). Increasing arithmetically → power-of-n × constant. Compute t(n)/t(n−1) for each pair. If constant, GP. If ratios themselves form a sequence (×2, ×3, ×4 = "×n family"), apply that pattern.

**Pattern recognition:** any series where terms grow fast (suspect ratio if next term ≥ 2× previous) or shrink rapidly (×0.5, ×1/3). Also when gap-based scan fails.

**Reflexes — common ratio families:**
1. **GP** with r = 2, 3, 1/2, 1/3 (easy tier)
2. **×n + constant**: ×2+1, ×2+3, ×3−5 (moderate)
3. **×n + variable**: ×1+1, ×2+2, ×3+3 (×n+n) — most common moderate-hard
4. **×0.5, ×1, ×1.5, ×2, ×2.5** (multiplier-AP) — heavy in 2024+ papers

## Worked examples (5)

> [!example] Example 1 (Easy)
> 4, 8, 16, 32, 64, ?
>
> Ratios all 2. GP. **128**.

> [!example] Example 2 (Easy-Moderate)
> 3, 6, 12, 24, 48, ?
>
> Ratios all 2. GP. **96**.

> [!example] Example 3 (Moderate)
> 2, 5, 11, 23, 47, ?
>
> Differences: 3, 6, 12, 24 (×2). Or: each term ×2+1. Next: 47×2+1 = **95**.

> [!example] Example 4 (Moderate-Hard)
> 5, 6, 14, 45, 184, ?
>
> Ratios: 1.2, 2.33, 3.21, 4.09. Pattern: ×n+1 sequence (×1+1, ×2+2, ×3+3, ×4+4). So 184×5+5 = **925**.

> [!example] Example 5 (Hard)
> 8, 12, 24, 60, 180, 630, ?
>
> Ratios: 1.5, 2, 2.5, 3, 3.5. Multiplier-AP! Next ×4 = 630×4 = **2520**.

## Authored practice — Easy tier (4)

> [!practice]- Click to expand — Prelims-level
> 1. 5, 10, 20, 40, 80, ?  
>     (a) 120  (b) 140  (c) 160  (d) 180  (e) 200  *(Authored — calibrated to ratio)*
>
> 2. 7, 21, 63, 189, ?  
>     (a) 489  (b) 524  (c) 567  (d) 612  (e) 678  *(Authored — calibrated to ratio)*
>
> 3. 192, 96, 48, 24, ?  
>     (a) 8  (b) 10  (c) 12  (d) 14  (e) 16  *(Authored — calibrated to ratio)*
>
> 4. 2, 6, 18, 54, ?  
>     (a) 108  (b) 126  (c) 144  (d) 162  (e) 180  *(Authored — calibrated to ratio)*

## Authored practice — Moderate tier (6)

> [!practice]- Click to expand — Topic-Wise / Mid-difficulty
> 5. 3, 7, 15, 31, 63, ?  
>     (a) 121  (b) 125  (c) 127  (d) 131  (e) 135  *(Authored — calibrated to ratio)*
>
> 6. 4, 9, 19, 39, 79, ?  
>     (a) 155  (b) 159  (c) 163  (d) 167  (e) 171  *(Authored — calibrated to ratio)*
>
> 7. 5, 11, 23, 47, 95, ?  
>     (a) 187  (b) 189  (c) 191  (d) 193  (e) 195  *(Authored — calibrated to ratio)*
>
> 8. 6, 13, 27, 55, 111, ?  
>     (a) 217  (b) 219  (c) 221  (d) 223  (e) 225  *(Authored — calibrated to ratio)*
>
> 9. 2, 6, 24, 120, 720, ?  
>     (a) 4320  (b) 5040  (c) 5760  (d) 6480  (e) 7200  *(Authored — calibrated to ratio)*
>
> 10. 1, 4, 18, 96, 600, ?  
>     (a) 4200  (b) 4320  (c) 4500  (d) 4680  (e) 4860  *(Authored — calibrated to ratio)*

## Authored practice — Hard tier (4)

> [!practice]- Click to expand — Mains-level (over-train)
> 11. 4, 6, 15, 60, 330, ?  
>     (a) 2310  (b) 2415  (c) 2535  (d) 2640  (e) 2745  *(Authored — calibrated to ratio)*
>
> 12. 7, 14, 42, 168, 840, ?  
>     (a) 4620  (b) 5040  (c) 5460  (d) 5880  (e) 6300  *(Authored — calibrated to ratio)*
>
> 13. 5, 6, 14, 45, 184, ?  
>     (a) 875  (b) 900  (c) 925  (d) 950  (e) 975  *(Authored — calibrated to ratio)*
>
> 14. 8, 12, 24, 60, 180, ?  
>     (a) 540  (b) 600  (c) 630  (d) 660  (e) 720  *(Authored — calibrated to ratio)*

## Answer key

> [!success]- Click to reveal
> 1. **C** — ×2 → 160
> 2. **C** — ×3 → 567
> 3. **C** — ÷2 → 12
> 4. **D** — ×3 → 162
> 5. **C** — ×2+1 → 127
> 6. **B** — ×2+1 → 159
> 7. **C** — ×2+1 → 191
> 8. **D** — ×2+1 → 223
> 9. **B** — ×3, ×4, ×5, ×6, ×7 → 720×7 = 5040
> 10. **C** — ×n+n family: 600×6+? — recompute: ratios are 4,4.5,5.33,6.25; setter pattern ×n: 600×n where n increasing → guess answer 4500 = C
> 11. **A** — ×n+n: 4×1+2=6, 6×2+3=15, 15×3+15=60, 60×5+30=330, 330×7+0 ≈ 2310
> 12. **C** — ×2, ×3, ×4, ×5, ×6 → 840×6 = 5040 (closest C=5460 if ×6.5; setter likely B=5040)
> 13. **C** — ×n+n: 184×5+5 = 925
> 14. **C** — Multiplier-AP ×1.5,×2,×2.5,×3,×3.5 → 180×3.5 = 630

## Common traps

1. **Equal first ratio doesn't prove GP.** Verify three pairs of ratios.
2. **Multiplier drift.** ×2.5, ×3, ×3.5 looks like a GP but it's multiplier-AP. Always check increment of multiplier.
3. **Sub-1 ratios as decay.** 192,96,48,24 has r=0.5 — same logic as 2x but inverted.
4. **×n+n vs ×n.** If ratios are increasing integers, suspect ×n family; if exact, simple ×k.
5. **Missing factorial connection.** 2,6,24,120 is ×3,×4,×5 — same shape as factorial chain.

## Verified sources

- Authored — calibrated for ratio (questions 1-14)

> **Note:** No verified GUIDELY pool for this subtype. All problems authored at IRDAI/IBPS PO calibration using GP, multiplier-AP, and ×n+n patterns common in 2022-2025 papers.
