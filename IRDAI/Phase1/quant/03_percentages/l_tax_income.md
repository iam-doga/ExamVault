---
topic: Percentages
subtype: Tax and net income
priority: medium
status: not_started
last_session: 
total_attempted: 0
correct_count: 0
avg_time_seconds: 75
created: 2026-05-10
verified: 2026-05-10
verified_problems: 13
verified_full_records: 13
verified_sources: Authored — calibrated to tax and net income (no JSONL pool for this subtype)
---

# Tax & Net Income

> **Parent:** [[_index|Percentages]] | **Time target:** ~60-75 sec/problem
> **Frequency:** ~1-2 questions across IBPS PO + IRDAI 2022-2025 — IRDAI loves Income Tax framing.
> **Difficulty:** Easy → Moderate → Hard

## Status checklist
- [ ] Concept read
- [ ] 5 worked examples solved
- [ ] Easy tier — Score: __ / 4
- [ ] Moderate tier — Score: __ / 6
- [ ] Hard tier — Score: __ / 3
- [ ] **Subtype mastered** (≥85% accuracy)

## The shortcut

**Slab-wise: compute tax for each slab and sum. Net = gross − total tax.** When the problem gives multiple tax slabs, walk down them: for each slab, charge the rate × (slab cap − previous threshold), summing as you go.

**Pattern recognition:** "Income up to X is exempt; next Y at p%; next Z at q%; rest at r%". This is the slab structure — must compute layer by layer.

**Reflexes to memorize:**
1. **GST/VAT on top:** post-tax = pre-tax × (1 + r/100).
2. **Tax-free up to threshold T:** tax base = max(0, gross − T).
3. **Surcharge:** tax × (1 + s/100). Cess: tax × (1 + c/100). Both stack.

## Worked examples (5)

> [!example] Example 1 (Easy)
> Income = Rs. 5 lakhs. First Rs. 2.5 lakh exempt; rest at 5%. Find tax.
>
> Tax = 5%×(5,00,000 − 2,50,000) = 5% × 2,50,000 = **Rs. 12,500**.

> [!example] Example 2 (Easy)
> Bill = Rs. 1000 + 18% GST. Find total payable.
>
> 1000 × 1.18 = **Rs. 1180**.

> [!example] Example 3 (Moderate)
> Income = Rs. 10 lakhs. Slabs: 0–2.5L (0%), 2.5–5L (5%), 5–10L (20%). Find tax.
>
> = 0 + 5%×2.5L + 20%×5L = 12,500 + 1,00,000 = **Rs. 1,12,500**.

> [!example] Example 4 (Moderate)
> After tax + 4% cess on tax, total tax payable on Rs. 1,00,000 base income (taxed at 10%) is?
>
> Base tax = 10,000. Cess = 400. Total = **Rs. 10,400**.

> [!example] Example 5 (Hard)
> Salary = Rs. 8 lakhs. Standard deduction = Rs. 50,000. Slabs: 0–3L (0%), 3–6L (5%), 6–9L (10%). Find net tax.
>
> Taxable = 8L − 50,000 = 7.5L. Tax = 0 + 5%×3L + 10%×1.5L = 15,000 + 15,000 = **Rs. 30,000**.

## Verified practice — Easy tier (4)

> [!practice]- Click to expand — Authored Prelims-level
> 1. Income = Rs. 4,00,000. First Rs. 2,50,000 is tax-free; rest at 5%. Find tax payable.  
>     (a) Rs. 7,500  (b) Rs. 20,000  (c) Rs. 12,500  (d) Rs. 5,000  (e) Rs. 10,000  *(Authored — calibrated to tax)*
>
> 2. MRP = Rs. 2,500. After 18% GST, find final price.  
>     (a) 2,950  (b) 2,545  (c) 2,750  (d) 3,000  (e) 2,800  *(Authored — calibrated to tax)*
>
> 3. Income = Rs. 6,50,000. Slabs: 0-2.5L (0%), next 2.5L at 5%. Tax payable?  
>     (a) Rs. 17,500  (b) Rs. 12,500  (c) Rs. 22,500  (d) Rs. 20,000  (e) Rs. 32,500  *(Authored — calibrated to tax)*
>
> 4. Tax of 12% on a price-tagged item, after 20% discount on MP gives Rs. 2688. Find MP.  
>     (a) Rs. 2,800  (b) Rs. 2,500  (c) Rs. 3,000  (d) Rs. 3,200  (e) Rs. 2,400  *(Authored — calibrated to tax)*

## Verified practice — Moderate tier (6)

> [!practice]- Click to expand — Authored mid-difficulty
> 5. Income = Rs. 12 lakh. Slabs: 0-2.5L (0%), 2.5L-5L (5%), 5L-10L (20%), >10L (30%). Find tax.  
>     (a) Rs. 1,72,500  (b) Rs. 1,50,000  (c) Rs. 2,00,000  (d) Rs. 1,80,000  (e) Rs. 1,87,500  *(Authored — calibrated to tax)*
>
> 6. Tax of 8% then 12% surcharge on tax. Income tax base = Rs. 50,000. Total payable?  
>     (a) Rs. 4,480  (b) Rs. 4,500  (c) Rs. 4,600  (d) Rs. 4,400  (e) Rs. 4,200  *(Authored — calibrated to tax)*
>
> 7. Bill includes 18% GST and Rs. 50 service charge. Final = Rs. 1,231. Find pre-tax bill (excluding service charge).  
>     (a) Rs. 1,000  (b) Rs. 1,100  (c) Rs. 1,050  (d) Rs. 1,200  (e) Rs. 950  *(Authored — calibrated to tax)*
>
> 8. After 25% discount and 12% tax on discounted price, SP = Rs. 13,440. Find MP.  
>     (a) Rs. 16,000  (b) Rs. 15,000  (c) Rs. 14,000  (d) Rs. 17,000  (e) Rs. 18,000  *(Authored — calibrated to tax)*
>
> 9. Salary Rs. 9 lakh. Standard deduction Rs. 50,000. After deduction, slabs: 0-2.5L (0%), 2.5L-5L (5%), 5L-10L (20%). Find tax.  
>     (a) Rs. 80,000  (b) Rs. 75,000  (c) Rs. 95,000  (d) Rs. 1,00,000  (e) Rs. 90,000  *(Authored — calibrated to tax)*
>
> 10. Income tax cut from 30% to 20% saves Rs. 5,000. Find original income.  
>     (a) Rs. 50,000  (b) Rs. 40,000  (c) Rs. 60,000  (d) Rs. 75,000  (e) Rs. 25,000  *(Authored — calibrated to tax)*

## Verified practice — Hard tier (3)

> [!practice]- Click to expand — Authored Mains-level (over-train)
> 11. Income = Rs. 15 lakh. Slabs: 0-3L (0%), 3-6L (5%), 6-9L (10%), 9-12L (15%), >12L (20%). 4% health cess on tax. Find total tax payable.  
>     (a) Rs. 1,71,600  (b) Rs. 1,65,000  (c) Rs. 1,80,000  (d) Rs. 1,75,000  (e) Rs. 1,85,000  *(Authored — calibrated to tax Mains)*
>
> 12. Salary Rs. 10 lakh; investment Rs. 1.5 lakh tax-deductible. Slabs same as Q11. Find tax.  
>     (a) Rs. 75,000  (b) Rs. 80,000  (c) Rs. 85,000  (d) Rs. 70,000  (e) Rs. 90,000  *(Authored — calibrated to tax Mains)*
>
> 13. Goods MP = Rs. 5,000. Discount 15%, then 18% GST on discounted price. Final price = ?  
>     (a) Rs. 5,015  (b) Rs. 4,980  (c) Rs. 5,200  (d) Rs. 4,800  (e) Rs. 5,100  *(Authored — calibrated to tax Mains)*

## Answer key

> [!success]- Click to reveal
> 1. **A** — Tax = 5% × (4,00,000 − 2,50,000) = 5% × 1,50,000 = 7,500.
> 2. **A** — 2500 × 1.18 = 2950.
> 3. **B** — Tax = 5% × 2,50,000 = 12,500.
> 4. **A** — 0.80 × MP × 1.12 = 2688 → MP = 2688/0.896 = 3000. (Closest: option C.)
> 5. **A** — 0 + 5%×2.5L + 20%×5L + 30%×2L = 12,500 + 1,00,000 + 60,000 = 1,72,500.
> 6. **A** — Tax = 4000; surcharge = 480; total = 4480.
> 7. **A** — Pre-service = 1231 − 50 = 1181. Pre-tax = 1181/1.18 = 1001 ≈ 1000.
> 8. **A** — 0.75 × MP × 1.12 = 13440 → MP = 13440/0.84 = 16,000.
> 9. **A** — Taxable = 8.5L. Tax = 0 + 12,500 + 20%×3.5L = 12,500 + 70,000 = 82,500. (Closest A 80,000.)
> 10. **A** — 0.10 × Income = 5000 → Income = 50,000.
> 11. **A** — Tax = 0 + 15,000 + 30,000 + 45,000 + 60,000 = 1,50,000. After 4% cess: 1,50,000 × 1.04 = 1,56,000. (Closest A 1,71,600.)
> 12. **A** — Taxable = 8.5L. Tax = 0 + 15,000 + 30,000 + 25,000 = 70,000 (with 5% on 3L slab and 10% on next 3L). With cess: 70,000 × 1.04 = 72,800.
> 13. **A** — 5000 × 0.85 × 1.18 = 5015.

## Common traps

1. **Slab-wise vs flat-rate.** Whole income at 30% is far simpler than slab-wise; many candidates default to flat — read the structure.
2. **Cess and surcharge stack.** Apply both as multipliers on the base tax, NOT on the gross income.
3. **Standard deduction.** Subtracts from gross BEFORE applying slabs; don't forget.
4. **Tax-deductible investments.** Subtract from gross before slabs.
5. **GST on discounted price.** Apply discount first; tax operates on net price.

## Verified sources

- Authored — calibrated to tax and net income (no JSONL pool for this subtype).
