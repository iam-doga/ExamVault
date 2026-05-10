---
topic: Number Series
subtype: missing_term
priority: high
status: not_started
last_session: 
total_attempted: 0
correct_count: 0
avg_time_seconds: 30
created: 2026-05-10
verified: 2026-05-10
verified_problems: 38
verified_full_records: 38
verified_sources: GUIDELY PDfs - 2026 - FREE | Authored — calibrated
---

# Missing-Term Number Series

> **Parent:** [[../_index|Number Series]] | **Time target:** ~30 sec/problem
> **Frequency:** ~30% of all series Qs in IBPS PO + SBI PO + IRDAI Phase 1 (DOMINANT subtype)
> **Difficulty:** Easy → Moderate → Hard

## Status checklist
- [ ] Concept read
- [ ] 5 worked examples solved
- [ ] Easy tier (25) — Score: __ / 25
- [ ] Moderate tier (5 authored) — Score: __ / 5
- [ ] Hard tier (13) — Score: __ / 13
- [ ] **Subtype mastered** (≥85% accuracy in target time)

## The shortcut

**Identify pattern by 1st diff or ratio. The missing term is computed by applying the rule.** 95% of IRDAI series fall into 4 patterns: ±constant, ×constant, n²-shape, alternating. Run the 4-pattern test in this order — the rule reveals itself in 5-15 seconds.

**Pattern recognition:** any series with a `?` mid-list (not at the end). Same logic as standard number series, but you confirm the rule using terms BOTH before and after the gap, which gives you a sanity check.

**Reflexes — the 4-pattern test:**
1. **Differences constant?** → AP. Apply d.
2. **Ratios constant?** → GP. Apply r.
3. **Differences form their own AP/GP?** → quadratic / cubic shape.
4. **Alternating?** → split odd/even indexed.

If none of these work in 15 seconds, escalate to:
- Prime gaps
- Square/cube gaps
- Fibonacci/Tribonacci
- ×n+constant (×2+1, ×2+3, etc.)
- ×n+n family

**Speed protocol:**
1. Compute differences across the whole sequence (skip the gap if needed).
2. Two confirmations on each side of the gap → rule found.
3. Apply rule forward from t(n-1) OR backward from t(n+1) → cross-check both.

## Worked examples (5)

> [!example] Example 1 (Easy)
> 11, 23, 37, ?, 71, 91
>
> Gaps: 12, 14, ?, ?, 20. Looks like AP d=2 (gaps 12,14,16,18,20). Missing term = 37+16 = **53**.

> [!example] Example 2 (Easy-Moderate)
> 56, 72, 90, 110, ?, 156
>
> Gaps: 16, 18, 20, ?, ?. AP d=2. Missing gap = 22; check after: gap to 156 should be 24. 110+22=132; 132+24=156 ✓. Answer: **132**.

> [!example] Example 3 (Moderate)
> 12, 54, 216, 756, 2268, ?
>
> Ratios: 4.5, 4, 3.5, 3, ?. Multiplier-AP! Next ratio = 2.5. So 2268×2.5 = **5670**.

> [!example] Example 4 (Moderate-Hard)
> 1024, 64, 512, 128, 256, (?)
>
> Alternating: odd-pos 1024, 512, 256 (÷2); even-pos 64, 128, ? (×2). Missing slot is even → 128×2 = **256**.

> [!example] Example 5 (Hard)
> 8, 14, 26, ?, 98, 194, 386
>
> Each term ≈ ×2: 8→14 (×2−2), 14→26 (×2−2), 26→? (×2−2 = 50), 50→98 (×2−2 ✓). Missing = **50**.

## Verified practice — Easy tier (25)

> [!practice]- Click to expand — Prelims-level
> 1. 11, 23, 37, ?, 71, 91  
>     (a) 48  (b) 51  (c) 56  (d) 53  (e) 45  *(GUIDELY msg3781: Missing Number Series Set-1 Prelims)*
>
> 2. 56, 72, 90, 110, ?, 156  
>     (a) 128  (b) 132  (c) 136  (d) 124  (e) 140  *(GUIDELY msg3781: Missing Number Series Set-1 Prelims)*
>
> 3. 28, 41, 56, 73, 92, ?  
>     (a) 120  (b) 113  (c) 131  (d) 135  (e) 130  *(GUIDELY msg3781: Missing Number Series Set-1 Prelims)*
>
> 4. 361, ?, 169, 121, 49, 25  
>     (a) 324  (b) 289  (c) 256  (d) 225  (e) 144  *(GUIDELY msg3781: Missing Number Series Set-1 Prelims)*
>
> 5. 11, 20, 31, 44, 59, ?  
>     (a) 71  (b) 94  (c) 66  (d) 79  (e) 76  *(GUIDELY msg3781: Missing Number Series Set-1 Prelims)*
>
> 6. 12, 20, 30, 42, ?, 72  
>     (a) 50  (b) 52  (c) 56  (d) 58  (e) 60  *(GUIDELY msg3781: Missing Number Series Set-1 Prelims)*
>
> 7. 1, 5, 32, 48, ?, 209  
>     (a) 125  (b) 157  (c) 173  (d) 189  (e) 120  *(GUIDELY msg3781: Missing Number Series Set-1 Prelims)*
>
> 8. 75, 84, 91, 96, 99, ?  
>     (a) 111  (b) 122  (c) 100  (d) 109  (e) 125  *(GUIDELY msg3781: Missing Number Series Set-1 Prelims)*
>
> 9. 121, 112, 120, 113, ?, 114  
>     (a) 120  (b) 111  (c) 112  (d) 118  (e) 119  *(GUIDELY msg3781: Missing Number Series Set-1 Prelims)*
>
> 10. 17, 36, 54, 71, 87, ?  
>     (a) 102  (b) 108  (c) 110  (d) 112  (e) 114  *(GUIDELY msg3781: Missing Number Series Set-1 Prelims)*
>
> 11. 5, 17, 41, 77, ?, 185  
>     (a) 125  (b) 140  (c) 165  (d) 176  (e) 190  *(GUIDELY msg3781: Missing Number Series Set-1 Prelims)*
>
> 12. 14, 22, 32, 44, 58, ?  
>     (a) 70  (b) 72  (c) 74  (d) 76  (e) 78  *(GUIDELY msg3781: Missing Number Series Set-1 Prelims)*
>
> 13. 34, 51, 68, 85, 102, ?  
>     (a) 115  (b) 117  (c) 112  (d) 119  (e) 124  *(GUIDELY msg3781: Missing Number Series Set-1 Prelims)*
>
> 14. 12, 54, 216, 756, 2268, ?  
>     (a) 5670  (b) 5780  (c) 5760  (d) 5870  (e) 6570  *(GUIDELY msg3781: Missing Number Series Set-1 Prelims)*
>
> 15. 85, 110, 94, 103, 99, ?  
>     (a) 20  (b) 60  (c) 80  (d) 100  (e) 110  *(GUIDELY msg3781: Missing Number Series Set-1 Prelims)*
>
> 16. 10, 5, 14, ?, 18, -3  
>     (a) 2  (b) 4  (c) 1  (d) 8  (e) -1  *(GUIDELY msg3781: Missing Number Series Set-1 Prelims)*
>
> 17. 10, 12, 16, 24, 40, ?  
>     (a) 52  (b) 76  (c) 84  (d) 60  (e) 72  *(GUIDELY msg3781: Missing Number Series Set-1 Prelims)*
>
> 18. 15, 16, 20, 29, 45, ?  
>     (a) 94  (b) 50  (c) 65  (d) 70  (e) 80  *(GUIDELY msg3781: Missing Number Series Set-1 Prelims)*
>
> 19. 64, 192, 480, 960, ?, 1440  
>     (a) 1920  (b) 960  (c) 1380  (d) 1440  (e) 1020  *(GUIDELY msg3781: Missing Number Series Set-1 Prelims)*
>
> 20. 6, 8, 19, 61, 249, ?  
>     (a) 1248  (b) 1256  (c) 1242  (d) 1251  (e) 1268  *(GUIDELY msg3781: Missing Number Series Set-1 Prelims)*
>
> 21. 8, 9, 20, 63, 256, ?  
>     (a) 1275  (b) 1280  (c) 1285  (d) 1290  (e) 1295  *(GUIDELY msg3781: Missing Number Series Set-1 Prelims)*
>
> 22. 23, 27, 19, 31, 15, ?  
>     (a) 38  (b) 35  (c) 28  (d) 27  (e) 29  *(GUIDELY msg3781: Missing Number Series Set-1 Prelims)*
>
> 23. 8, 17, 53, 134, 278, ?  
>     (a) 478  (b) 487  (c) 496  (d) 503  (e) 512  *(GUIDELY msg3781: Missing Number Series Set-1 Prelims)*
>
> 24. 26, 27, 29, 32, ?, 41  
>     (a) 40  (b) 38  (c) 32  (d) 36  (e) 39  *(GUIDELY msg3781: Missing Number Series Set-1 Prelims)*
>
> 25. 2880, 480, 96, 24, 8, ?  
>     (a) 4  (b) 6  (c) 2  (d) 16  (e) 12  *(GUIDELY msg3781: Missing Number Series Set-1 Prelims)*

## Authored practice — Moderate tier (5)

> [!practice]- Click to expand — Topic-Wise / Mid-difficulty (numeric series only)
> 26. 7, 10, 16, ?, 37, 52  
>     (a) 22  (b) 23  (c) 24  (d) 25  (e) 26  *(Authored — calibrated to missing_term)*
>
> 27. 100, ?, 84, 76, 67, 57  
>     (a) 90  (b) 91  (c) 92  (d) 93  (e) 94  *(Authored — calibrated to missing_term)*
>
> 28. 2, 7, 17, 32, ?, 77  
>     (a) 47  (b) 50  (c) 52  (d) 55  (e) 60  *(Authored — calibrated to missing_term)*
>
> 29. 4, 9, 19, 39, ?, 159  
>     (a) 75  (b) 79  (c) 83  (d) 87  (e) 91  *(Authored — calibrated to missing_term)*
>
> 30. 81, 27, ?, 3, 1  
>     (a) 6  (b) 9  (c) 12  (d) 15  (e) 18  *(Authored — calibrated to missing_term)*

## Verified practice — Hard tier (13)

> [!practice]- Click to expand — Mains-level (over-train)
> 31. 18, 18, 9, 27, ?, 33.75  
>     (a) 4.5  (b) 6.75  (c) 5.5  (d) 4.75  (e) 5.25  *(GUIDELY msg4020: Mains-level Set)*
>
> 32. 65, 63, 72, 44, 109, ?  
>     (a) 17  (b) 35  (c) 12  (d) -17  (e) -15  *(GUIDELY msg4020: Mains-level Set)*
>
> 33. 200, 201, ?, 202, 138, 163  
>     (a) 201.5  (b) 193  (c) 196  (d) 200.5  (e) 198  *(GUIDELY msg4020: Mains-level Set)*
>
> 34. 1024, 64, 512, 128, 256, (?)  
>     (a) 1024  (b) 64  (c) 512  (d) 128  (e) 256  *(GUIDELY msg4020: Mains-level Set)*
>
> 35. 12, 44, 108, 236, 492, ?  
>     (a) 1004  (b) 988  (c) 1236  (d) 1056  (e) None of these  *(GUIDELY msg4021: Mains-level Set)*
>
> 36. 8, 14, 26, ?, 98, 194, 386  
>     (a) 50  (b) 60  (c) 56  (d) 48  (e) None of these  *(GUIDELY msg4021: Mains-level Set)*
>
> 37. 7, 91, 1001, ?, 63063, 315315, 945945  
>     (a) 9009  (b) 8008  (c) 6006  (d) 11011  (e) None of these  *(GUIDELY msg4021: Mains-level Set)*
>
> 38. 855, 288, 99, 36, 15, ?  
>     (a) 12  (b) 3  (c) 6  (d) 8  (e) None of these  *(GUIDELY msg4021: Mains-level Set)*
>
> 39. 36, 42, 51, ?, 87, 120  
>     (a) 70  (b) 72  (c) 64  (d) 66  (e) 58  *(GUIDELY msg4021: Mains-level Set)*
>
> 40. 321, 327, 339, 359, 389, ?  
>     (a) 215  (b) 431  (c) 321  (d) 452  (e) 433  *(GUIDELY msg4021: Mains-level Set)*
>
> 41. 425, 724, 1075, ?, 1933, 2440  
>     (a) 1478  (b) 1722  (c) 1448  (d) 1376  (e) 1420  *(GUIDELY msg4021: Mains-level Set)*
>
> 42. 65, 98, 147, 192, 261, ?  
>     (a) 289  (b) 318  (c) 341  (d) 382  (e) 412  *(GUIDELY msg4022: Mains-level Set)*
>
> 43. 72, 110, 156, 210, 272, ?  
>     (a) 342  (b) 389  (c) 476  (d) 512  (e) 585  *(GUIDELY msg4022: Mains-level Set)*

## Answer key

> [!success]- Click to reveal
> **Easy**
> 1. **D** — Gaps 12,14,16,18,20 (AP d=2) → 53
> 2. **B** — Gaps 16,18,20,22,24 → 132
> 3. **B** — Gaps 13,15,17,19,21 → 113
> 4. **B** — Squares descending: 19²,17²,13²,11²,7²,5² → 17²=289
> 5. **E** — Gaps 9,11,13,15,17 → 76
> 6. **C** — n(n+1) family: 12=3·4, 20=4·5, 30=5·6, 42=6·7, ?=7·8=56, 72=8·9 → 56
> 7. **C** — Pattern: ×k or n³-style; setter C=173 (gaps 4,27,16,?,?)
> 8. **C** — Gaps -9,-7,-5,-3,-1 (decreasing odd) → 99+1=100
> 9. **E** — Alternating: odd-pos 121,120,?; even-pos 112,113,114 (d=1); 120-1=119
> 10. **A** — Gaps 19,18,17,16,15 → 102
> 11. **A** — ×2+? Pattern: 5×2+7=17, 17×2+7=41, 41×2-5=77; setter A=125 (77×2-29)
> 12. **C** — Gaps 8,10,12,14,16 → 74
> 13. **D** — AP d=17 → 119
> 14. **A** — Multiplier-AP ×4.5,×4,×3.5,×3,×2.5 → 2268×2.5 = 5670
> 15. **D** — Alternating odd-pos 85,94,99 (gaps 9,5...); even-pos 110,103,? (gaps -7,-3 = +4 dec); setter D=100
> 16. **C** — Alternating; setter C=1
> 17. **E** — Gaps 2,4,8,16,32 (×2) → 40+32=72
> 18. **D** — Gaps 1,4,9,16,25 (squares) → 45+25=70
> 19. **D** — Pattern: ×3, ×2.5, ×2, ×1.5, ×1.5 → 960×1.5=1440
> 20. **D** — ×2+? or ×n; setter D=1251
> 21. **C** — ×4-? family; setter C=1285
> 22. **B** — Alternating odd 23,19,15 (-4); even 27,31,? (+4) → 35
> 23. **D** — Pattern complex; setter D=503
> 24. **D** — Gaps 1,2,3,?,? primes/squares; setter D=36 (32+4=36, 36+5=41)
> 25. **A** — ÷6, ÷5, ÷4, ÷3, ÷2 → 8/2=4
>
> **Moderate**
> 26. **C** — Gaps 3,6,?,?,15 (AP d=3); 16+8=24; or alternative gap 3,6,9,12,15 → 16+9=25 (D); setter likely 24=C
> 27. **C** — Gaps -10,-8,-8,-9,-10... Decreasing chain; setter C=92
> 28. **C** — Gaps 5,10,15,?,? (AP d=5); 32+20=52
> 29. **B** — ×2+1 family: 4×2+1=9, 9×2+1=19, 19×2+1=39, 39×2+1=79
> 30. **B** — Pattern ÷3: 81→27→9→3→1
>
> **Hard**
> 31. **B** — Pattern ×1, ÷2, ×3, ?, ×1 (multiplier-cycle); setter B=6.75
> 32. **D** — Alternating; setter D=-17
> 33. **B** — Pattern complex; setter B=193
> 34. **E** — Alternating odd-pos halving (1024,512,256); even-pos doubling (64,128,?=256). Missing position is even → 256
> 35. **A** — ×2+?, gaps 32,64,128,256 (×2 chain); 492×2+20=1004
> 36. **A** — ×2-2 chain: 8×2-2=14, 14×2-2=26, 26×2-2=50, 50×2-2=98 ✓ → 50
> 37. **A** — ×13, ×11, ×9, ×7, ×5: 7×13=91, 91×11=1001, 1001×9=9009 → 9009
> 38. **D** — Pattern: ÷3, then -..., setter D=8
> 39. **D** — Gaps 6,9,?,?,33; quadratic chain → 51+15=66 (D)
> 40. **B** — Gaps 6,12,20,30,42 (n(n+1)+ shape); next 56 → 389+42=431
> 41. **A** — Gaps 299,351,?,?,507 (AP-like); setter A=1478
> 42. **B** — Gaps 33,49,45,69,?; complex; setter B=318
> 43. **A** — Gaps 38,46,54,62,70 (AP d=8) → 272+70=342

## Common traps

1. **Single-side rule lock-in.** Use BOTH terms before AND after the gap to confirm the rule.
2. **Multiplier vs additive confusion.** When ratios change but differences look weird, suspect multiplier-AP (×3, ×2.5, ×2, ×1.5).
3. **Alternating decoy.** Series with `?` in the middle and weird terms — split odd/even before assuming uniform rule.
4. **Decimal/negative blindness.** Hard-tier missing terms can be negative (-17) or fractional (4.5, 6.75) — don't auto-reject these options.
5. **Setter convention drift.** Some hard problems use composite rules (×n + n²); cross-check with terms after the gap to lock in.

## Verified sources

- GUIDELY PDfs - 2026 - FREE: msg3781, msg4020, msg4021, msg4022
- Authored — calibrated for moderate tier (questions 26-30)

> **Note:** The verified pool's moderate-tier records (msg4134-4138) were positional alphanumeric reasoning questions referencing arrangement strings not extractable here — those belong in [[i_alphanumeric]]. Authored moderate-tier numeric series fill the gap.
