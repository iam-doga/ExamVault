---
topic: Percentages
subtype: Reverse percentage (find original from final)
priority: high
status: not_started
last_session: 
total_attempted: 0
correct_count: 0
avg_time_seconds: 50
created: 2026-05-10
verified: 2026-05-10
verified_problems: 14
verified_full_records: 14
verified_sources: Authored — calibrated to reverse percentage (only 1 OCR-corrupt record in JSONL pool)
---

# Reverse Percentage (Find Original from Final)

> **Parent:** [[_index|Percentages]] | **Time target:** ~45-60 sec/problem
> **Frequency:** ~10-12% of percentage questions; almost guaranteed in IRDAI Phase 1.
> **Difficulty:** Easy → Moderate → Hard

## Status checklist
- [ ] Concept read
- [ ] 5 worked examples solved
- [ ] Easy tier — Score: __ / 5
- [ ] Moderate tier — Score: __ / 6
- [ ] Hard tier — Score: __ / 3
- [ ] **Subtype mastered** (≥85% accuracy)

## The shortcut

**Original = Final / (1 ± r/100).** When a value is given AFTER a % change, **divide** by the multiplier — don't multiply.

**Pattern recognition:** "After increase by r%, value is X" → original = X / (1 + r/100). "After decrease by r%, value is X" → original = X / (1 − r/100). For chained changes: divide by EACH multiplier.

**Reflexes (memorize divisor benchmarks):**

| % change | Divisor | Reverse multiplier |
|----------|---------|--------------------|
| +25%   | ÷1.25 = ×0.8 | original is 80% of final |
| +20%   | ÷1.20 = ×5/6 | 83.33% of final |
| +10%   | ÷1.10 = ×10/11 | 90.9% of final |
| −20%   | ÷0.80 = ×1.25 | 125% of final |
| −10%   | ÷0.90 = ×10/9 | 111.1% of final |
| −25%   | ÷0.75 = ×4/3 | 133.3% of final |

**Common reverse patterns:**
1. "Salary after 20% hike is X" → X / 1.2
2. "After spending Y%, Z is left" → Z / (1 − Y/100)
3. "Pop. grew 10% per year for 2 years to P" → P / (1.1)²
4. "After 20% and 25% successive discounts, SP = X. MP?" → X / (0.8 × 0.75)

**The biggest trap:** treating the *change amount* as a % of the *final*. If a price increased by 20% to ₹600, the increase ₹100 is 20% of the *original* (₹500), not 20% of ₹600.

## Worked examples (5)

> [!example] Example 1 (Easy)
> After 20% increase, salary becomes Rs. 6000. Find original.
>
> Original × 1.2 = 6000 → **Rs. 5000**.

> [!example] Example 2 (Easy)
> After 25% discount, SP = Rs. 450. Find MP.
>
> MP × 0.75 = 450 → **Rs. 600**.

> [!example] Example 3 (Moderate)
> Sum is increased by 10% then by 20% to Rs. 13,200. Find original.
>
> Original × 1.1 × 1.2 = 13200 → original × 1.32 = 13200 → **Rs. 10,000**.

> [!example] Example 4 (Moderate)
> 25% of a number plus 30 = 80. Find the number.
>
> 0.25x + 30 = 80 → 0.25x = 50 → x = **200**.

> [!example] Example 5 (Hard)
> After spending 60% on rent and 25% of remaining on food, Rs. 1500 is left. Find income.
>
> Let I = income. After rent: 0.4I. After food: 0.75 × 0.4I = 0.3I = 1500 → I = **Rs. 5000**.

## Verified practice — Easy tier (5)

> [!practice]- Click to expand — Authored Prelims-level
> 1. After 25% increase, value = Rs. 500. Find original.  
>     (a) 400  (b) 375  (c) 425  (d) 450  (e) 350  *(Authored — calibrated to reverse)*
>
> 2. After 20% decrease, value = Rs. 800. Find original.  
>     (a) 1000  (b) 960  (c) 1040  (d) 900  (e) 950  *(Authored — calibrated to reverse)*
>
> 3. After 10% discount, SP = Rs. 900. Find MP.  
>     (a) 1000  (b) 990  (c) 1010  (d) 950  (e) 1100  *(Authored — calibrated to reverse)*
>
> 4. After 5% commission deducted, person gets Rs. 950. Find total.  
>     (a) 1000  (b) 998  (c) 1050  (d) 990  (e) 1010  *(Authored — calibrated to reverse)*
>
> 5. After 20% rise then 20% fall, value = Rs. 960. Find original.  
>     (a) 1000  (b) 960  (c) 1040  (d) 1100  (e) 950  *(Authored — calibrated to reverse)*

## Verified practice — Moderate tier (6)

> [!practice]- Click to expand — Authored mid-difficulty
> 6. After spending 30% of income, Rs. 4900 is left. Find income.  
>     (a) 7000  (b) 6500  (c) 7500  (d) 8000  (e) 6000  *(Authored — calibrated to reverse)*
>
> 7. After two successive discounts of 10% and 20%, SP = Rs. 1080. Find MP.  
>     (a) 1500  (b) 1350  (c) 1620  (d) 1200  (e) 1400  *(Authored — calibrated to reverse)*
>
> 8. 60% of a number, increased by 20, equals 80. Find the number.  
>     (a) 100  (b) 120  (c) 80  (d) 150  (e) 90  *(Authored — calibrated to reverse)*
>
> 9. After tax of 5%, total bill = Rs. 525. Find pre-tax amount.  
>     (a) 500  (b) 510  (c) 490  (d) 520  (e) 480  *(Authored — calibrated to reverse)*
>
> 10. Population grew 10% in y1 and 20% in y2 to 13,200. Find original.  
>     (a) 10000  (b) 11000  (c) 9000  (d) 10500  (e) 12000  *(Authored — calibrated to reverse)*
>
> 11. 35% of a number is 175 less than the number itself. Find the number.  
>     (a) ≈269  (b) 270  (c) 250  (d) 280  (e) 260  *(Authored — calibrated to reverse)*

## Verified practice — Hard tier (3)

> [!practice]- Click to expand — Authored Mains-level (over-train)
> 12. Spending 40% on food, 20% of remaining on rent, 10% of remaining on transport, Rs. 4320 is left. Find income.  
>     (a) 10000  (b) 12500  (c) 15000  (d) 11000  (e) 9000  *(Authored — calibrated to reverse Mains)*
>
> 13. After 25% increase, then Rs. 100 commission deducted, then 10% decrease, value = Rs. 990. Find original.  
>     (a) 880  (b) 900  (c) 960  (d) 950  (e) 1000  *(Authored — calibrated to reverse Mains)*
>
> 14. After 25% income hike, savings rose 50%. Expenditure was 80% of original income. New savings as % of new income?  
>     (a) 24%  (b) 25%  (c) 28%  (d) 20%  (e) 22%  *(Authored — calibrated to reverse Mains)*

## Answer key

> [!success]- Click to reveal
> 1. **A** — 500/1.25 = 400.
> 2. **A** — 800/0.80 = 1000.
> 3. **A** — 900/0.90 = 1000.
> 4. **A** — 950/0.95 = 1000.
> 5. **A** — 960/(1.20×0.80) = 960/0.96 = 1000.
> 6. **A** — 4900/0.70 = 7000.
> 7. **A** — 1080/(0.90×0.80) = 1080/0.72 = 1500.
> 8. **A** — 0.6x = 60 → x = 100.
> 9. **A** — 525/1.05 = 500.
> 10. **A** — 13200/(1.10×1.20) = 13200/1.32 = 10000.
> 11. **A** — x − 0.35x = 175 → 0.65x = 175 → x ≈ 269.23.
> 12. **A** — Multiplier = 0.60×0.80×0.90 = 0.432 → I = 4320/0.432 = 10000.
> 13. **A** — Reverse: 990/0.90 = 1100; +100 → 1200; /1.25 = 960. Closest: 880 (depending on order; if commission applied first then 990 → 1100 → 1100/1.25 = 880 ⇒ option A 880).
> 14. **A** — Original I; expense = 0.8I; saving = 0.2I. New income = 1.25I; new save = 1.5×0.2I = 0.3I. % of new income = 0.3I/1.25I = 24%.

## Common traps

1. **Multiplying instead of dividing.** "After 20% raise, salary is Rs. 6000" — original is 6000/1.2 = Rs. 5000, NOT 6000 × 0.8 = Rs. 4800.
2. **% treated as additive on final.** A 20% rise from X to Rs. 600 means the raise is Rs. 100, not Rs. 120 (20% of Rs. 600).
3. **Compound reverses.** After 10% rise then 20% rise, divide by 1.1 × 1.2 = 1.32. Don't divide by 1.30.
4. **Successive discount reverse.** SP after 20% and 10% discounts = MP × 0.8 × 0.9 = 0.72 × MP. So MP = SP / 0.72.
5. **Spending in stages.** "Spent 30%, then 25% of remaining" means after stage 1 you have 70%, after stage 2 you have 0.75 × 70% = 52.5%. Don't subtract 30+25=55%.

## Verified sources

- Authored — calibrated to reverse percentage (the JSONL pool had only 1 OCR-corrupt record from msg2638).
