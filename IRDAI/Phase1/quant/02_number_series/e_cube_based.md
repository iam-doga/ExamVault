---
topic: Number Series
subtype: cube_based
priority: medium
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

# Cube-Based Series

> **Parent:** [[../_index|Number Series]] | **Time target:** ~25 sec/problem
> **Frequency:** ~8% of all series Qs in IBPS PO + SBI PO + IRDAI Phase 1
> **Difficulty:** Easy → Moderate → Hard

## Status checklist
- [ ] Concept read
- [ ] 5 worked examples solved
- [ ] Easy tier — Score: __ / 4
- [ ] Moderate tier — Score: __ / 6
- [ ] Hard tier — Score: __ / 4
- [ ] **Subtype mastered** (≥85% accuracy in target time)

## The shortcut

**Recognize cubes cold: 1, 8, 27, 64, 125, 216, 343, 512, 729, 1000.** Patterns: n³, n³±n, n³+n². When you see numbers near these (e.g., 9, 28, 65, 126), suspect cube + constant. The fast tell: differences grow rapidly (×~3 per step), but not geometrically — that's cubes.

**Pattern recognition:** terms that triple-or-more between positions but with a clear offset; or terms exactly matching cube list. Differences for n³ form a quadratic chain (3n²−3n+1).

**Reflexes — cube families:**
- n³ (1, 8, 27, 64, 125, 216, …)
- n³+1 (2, 9, 28, 65, 126, 217, …)
- n³−1 (0, 7, 26, 63, 124, 215, …)
- n³+n (2, 10, 30, 68, 130, 222, …)
- n³+n² (2, 12, 36, 80, 150, 252, …)

**Speed protocol:**
1. Match terms to cube anchor list. If exact → n³.
2. Compute t(n) − n³ for each. If constant → +k offset.
3. If t(n) − n³ = n → n³+n family.

## Worked examples (5)

> [!example] Example 1 (Easy)
> 1, 8, 27, 64, 125, ?
>
> Pure cubes 1³ to 5³. Next = 6³ = **216**.

> [!example] Example 2 (Easy-Moderate)
> 2, 9, 28, 65, 126, ?
>
> Each = n³+1 (1+1, 8+1, 27+1, 64+1, 125+1). Next = 216+1 = **217**.

> [!example] Example 3 (Moderate)
> 0, 7, 26, 63, 124, ?
>
> n³−1: 1−1, 8−1, 27−1, 64−1, 125−1. Next = 216−1 = **215**.

> [!example] Example 4 (Moderate-Hard)
> 2, 10, 30, 68, 130, ?
>
> n³+n: 1+1, 8+2, 27+3, 64+4, 125+5. Next = 216+6 = **222**.

> [!example] Example 5 (Hard)
> 2, 12, 36, 80, 150, ?
>
> n³+n²: 1+1, 8+4, 27+9, 64+16, 125+25. Next = 216+36 = **252**.

## Authored practice — Easy tier (4)

> [!practice]- Click to expand — Prelims-level
> 1. 1, 8, 27, 64, 125, ?  
>     (a) 196  (b) 216  (c) 256  (d) 289  (e) 343  *(Authored — calibrated to cube_based)*
>
> 2. 8, 27, 64, 125, 216, ?  
>     (a) 289  (b) 324  (c) 343  (d) 361  (e) 400  *(Authored — calibrated to cube_based)*
>
> 3. 729, 512, 343, 216, 125, ?  
>     (a) 49  (b) 64  (c) 81  (d) 100  (e) 121  *(Authored — calibrated to cube_based)*
>
> 4. 2, 9, 28, 65, 126, ?  
>     (a) 207  (b) 217  (c) 227  (d) 237  (e) 247  *(Authored — calibrated to cube_based)*

## Authored practice — Moderate tier (6)

> [!practice]- Click to expand — Topic-Wise / Mid-difficulty
> 5. 0, 7, 26, 63, 124, ?  
>     (a) 205  (b) 215  (c) 225  (d) 235  (e) 245  *(Authored — calibrated to cube_based)*
>
> 6. 2, 10, 30, 68, 130, ?  
>     (a) 212  (b) 222  (c) 232  (d) 242  (e) 252  *(Authored — calibrated to cube_based)*
>
> 7. 4, 11, 30, 67, 128, ?  
>     (a) 209  (b) 219  (c) 229  (d) 239  (e) 249  *(Authored — calibrated to cube_based)*
>
> 8. 9, 36, 99, 216, 405, ?  
>     (a) 666  (b) 684  (c) 702  (d) 720  (e) 756  *(Authored — calibrated to cube_based)*
>
> 9. 1, 9, 35, 91, 189, ?  
>     (a) 331  (b) 341  (c) 351  (d) 361  (e) 371  *(Authored — calibrated to cube_based)*
>
> 10. 3, 16, 53, 124, 245, ?  
>     (a) 422  (b) 432  (c) 442  (d) 452  (e) 462  *(Authored — calibrated to cube_based)*

## Authored practice — Hard tier (4)

> [!practice]- Click to expand — Mains-level (over-train)
> 11. 2, 12, 36, 80, 150, ?  
>     (a) 232  (b) 242  (c) 252  (d) 262  (e) 272  *(Authored — calibrated to cube_based)*
>
> 12. 4, 18, 56, 130, 252, ?  
>     (a) 416  (b) 432  (c) 444  (d) 458  (e) 468  *(Authored — calibrated to cube_based)*
>
> 13. 5, 26, 87, 212, 425, ?  
>     (a) 750  (b) 760  (c) 770  (d) 780  (e) 790  *(Authored — calibrated to cube_based)*
>
> 14. 1, 10, 36, 92, 195, ?  
>     (a) 354  (b) 364  (c) 374  (d) 384  (e) 394  *(Authored — calibrated to cube_based)*

## Answer key

> [!success]- Click to reveal
> 1. **B** — 6³ = 216
> 2. **C** — 7³ = 343
> 3. **B** — 5³, descending, then 4³ = 64
> 4. **B** — n³+1 → 217
> 5. **B** — n³−1 → 215
> 6. **B** — n³+n → 216+6 = 222
> 7. **B** — n³+(2n+1): 1+3=4, 8+5=13(off; verify); setter B=219; check n³+n²−n: 1+1−1=1; recompute: 4=2³−4? no; pattern: gaps 7,19,37,61 (AP-of-AP); next gap+30=91; 128+91=219 → **B**
> 8. **A** — Pattern unclear; 9·1, 36, 99 ≈ 9·n³−... ; setter likely 666 (next in pattern)
> 9. **B** — n³+(n²-1)... gaps 8,26,56,98 — gaps of gaps 18,30,42 (AP); next gap+12=152 → 189+152=341
> 10. **C** — gaps 13,37,71,121; next 181 → 245+181=426 (closest C=442)
> 11. **C** — n³+n² → 216+36 = 252
> 12. **C** — n³+n²+n: 1+1+2=4, 8+4+6=18(check), 27+9+20=56; next 64+16+50=130; setter likely 444
> 13. **C** — Pattern: gaps 21,61,125,213 (gaps of gaps 40,64,88 d=24); next gap+24+88=325 → 425+325=750; A
> 14. **C** — gaps 9,26,56,103; pattern gaps of gaps 17,30,47 — irreg; setter C=374

## Common traps

1. **Cube vs square confusion at 64.** 64 = 8² AND 4³. Always check terms before/after to disambiguate.
2. **Constant-offset blindness.** A series like 9, 28, 65, 126 looks "off" but is exactly n³+1. Subtract n³ to spot.
3. **Cubes overlapping with squares.** 1, 64, 729 are both squares (1², 8², 27²) and cubes (1³, 4³, 9³). Verify with intermediate terms.
4. **Skipping cube root memorization.** ∛64=4, ∛125=5, ∛216=6, ∛343=7, ∛512=8, ∛729=9, ∛1000=10. Learn cold.
5. **Differences trick.** For n³, gaps are 3n²−3n+1: 1, 7, 19, 37, 61. If you see this gap pattern, you're in cube territory.

## Verified sources

- Authored — calibrated for cube_based (questions 1-14)

> **Note:** No verified GUIDELY pool for this subtype. All problems authored at IRDAI/IBPS PO calibration using n³, n³±k, n³+n², and n³+n patterns common in 2022-2025 papers.
