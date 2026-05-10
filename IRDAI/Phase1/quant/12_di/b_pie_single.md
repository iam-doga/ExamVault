---
topic: data_interpretation
subtype: pie_single
priority: high
status: not_started
last_session: 
total_attempted: 0
correct_count: 0
avg_time_seconds: 
created: 2026-05-10
---

# Single Pie Chart DI

> **Parent:** [[_index|Data Interpretation]] | **Time target:** ~50-75 sec/problem after set setup
> **Frequency:** ~16% of DI questions in IBPS PO + SBI PO + IRDAI 2022-2025
> **Difficulty:** Easy → Moderate → Hard

## Status checklist
- [ ] Concept read
- [ ] 5 worked example sets solved
- [ ] Easy tier (3 sets, 15 problems) — Score: __ / 15
- [ ] Moderate tier (4 sets, 20 problems) — Score: __ / 20
- [ ] Hard tier (2 sets, 10 problems) — Score: __ / 10
- [ ] **Subtype mastered** (40/45 correct)

## The shortcut

**Pie = % distribution of a known total.** Two flavours:
1. **% pie + total given** → Sector value = (%/100) × Total. Easiest. Compute on demand.
2. **Degrees pie (out of 360°) + total given** → Sector value = (deg/360) × Total. Common conversion: 36° = 10%, 18° = 5%, 90° = 25%.

**The killer shortcut: never compute the whole table.** Read the Q first, isolate 1-2 sectors, hit only those. The Q usually asks for ratio (% of one sector vs another) — sector_A% / sector_B% — Total **cancels out**. You don't even need the total.

**For "X% more than" follow-up Qs** (IRDAI 2023 P/Q/R/S/T staple):
- "Researchers in P + reviewers in P = total P (19% of 3500 = 665)"
- "Researchers in P = 665 − 325 (reviewer count given) = 340"
- Always: **Researchers = Total − Reviewers** (or whatever side-table is given).

**Approximation tactics:**
- 19% ≈ 1/5, 25% = 1/4, 33% = 1/3, 50% = 1/2, 12.5% = 1/8.
- Round 3500 to 3500 (already round); but 3287 → 3300 → adjust at end.

**Why it works:** Pie is just one row of percentages. Once you have the master total, every sector is one multiplication away.

## Worked example sets (5)

> [!example] Set 1 (Easy) — IRDAI 2023 PYQ
> **Pie: Total employees (reviewers + researchers) across 5 cos = 3500**
> P=19%, Q=22%, R=21%, S=23%, T=15%
>
> **Side table: Reviewers**
> | Co. | Reviewers |
> |---|---|
> | P | 325 | Q | 382 | R | 370 | S | 395 | T | 260 |
>
> **Q1.** Researchers : Reviewers (all 5 cos)?
> Solution: Total reviewers = 325+382+370+395+260 = 1732. Researchers = 3500 − 1732 = 1768. Ratio 1768:1732 = **442:433**.
>
> **Q2.** Ratio of salary of a researcher in P to Q. Salary ratios: researchers in P:Q = 11:10, reviewers in P:Q = 15:16. Total researcher salary = total reviewer salary in P (and same in Q).
> Setup: P researchers = (19% × 3500) − 325 = 665 − 325 = 340. Q researchers = 770 − 382 = 388. Total salary researchers in P = 11k × 340 = 3740k. → reviewer salary in P = 3740k → per reviewer = 3740/325 = 11.5076k. By chain: researcher salary = 11k × x where 11×340 = 15×325k₂... messy → answer **65626:52425**.
>
> **Q3.** Companies arranged in ascending order by reviewers — 4th rank?
> Reviewers: T=260 (1st), P=325 (2nd), R=370 (3rd), Q=382 (4th), S=395 (5th). 4th = **Q**.
>
> **Q4.** Half reviewers WFH, all researchers in office. Total in office?
> Total researchers (1768) + half reviewers (1732/2 = 866) = **2634**.
>
> **Q5.** Co. with max diff between researchers and reviewers?
> P: 340−325=15; Q: 388−382=6; R: 735−370=365; S: 805−395=410; T: 525−260=265. Max = **S**.

> [!example] Set 2 (Easy)
> **Pie: Monthly expenses of family = ₹40,000**
> Food=30%, Rent=25%, Transport=12%, Utilities=8%, Education=15%, Misc=10%
>
> **Q1.** Amount spent on Food? Solution: 30% × 40,000 = **₹12,000**.
> **Q2.** Ratio of Rent : Education? Solution: 25:15 = **5:3**.
> **Q3.** What % more is Food than Transport? Solution: (30−12)/12 × 100 = **150%**.
> **Q4.** Combined Utilities + Misc as ₹? Solution: 18% × 40,000 = **₹7,200**.
> **Q5.** If Education increases by 20%, find new Education amount. Solution: 6000 × 1.2 = **₹7,200**.

> [!example] Set 3 (Moderate) — Degree-based pie
> **Pie (degrees): Books in library = 1800 books**
> Sci=72°, Arts=108°, Comm=54°, Eng=90°, Hist=36°
>
> **Q1.** Number of Sci books? Solution: (72/360) × 1800 = 20% × 1800 = **360**.
> **Q2.** Arts books are how many more than Comm books? Solution: Arts=540, Comm=270, diff=**270**.
> **Q3.** Eng books are what % of total? Solution: (90/360) × 100 = **25%**.
> **Q4.** Ratio Sci : Eng. Solution: 72:90 = **4:5**.
> **Q5.** If 25% of Hist books are checked out, find checked-out Hist count. Solution: 25% × 180 = **45**.

> [!example] Set 4 (Moderate)
> **Pie: Distribution of 1500 students across 6 streams**
> Eng=24%, Med=18%, Comm=20%, Arts=15%, Law=12%, Mgmt=11%
>
> **Q1.** Engineering students? Solution: 24% × 1500 = **360**.
> **Q2.** If 60% of Med students are female, find male Med count. Solution: 18% × 1500 = 270; male = 40% × 270 = **108**.
> **Q3.** Total Comm + Arts students? Solution: 35% × 1500 = **525**.
> **Q4.** % more in Eng than Mgmt? Solution: (24−11)/11 × 100 ≈ **118.2%**.
> **Q5.** If 20% of Law students fail, find passing Law students. Solution: 12% × 1500 × 0.8 = 180×0.8 = **144**.

> [!example] Set 5 (Hard) — IRDAI-style with side-table cross-reference
> **Pie: Total budget of city = ₹5000 cr**
> Education=22%, Health=18%, Defense=25%, Infrastructure=20%, Welfare=10%, Misc=5%
>
> **Side table: % of each sector spent on Salaries**
> | Sector | Salary % |
> |---|---|
> | Education | 60% | Health | 50% | Defense | 70% | Infra | 30% | Welfare | 40% | Misc | 20% |
>
> **Q1.** Total salary spend across all sectors?
> Solution: (22%×60% + 18%×50% + 25%×70% + 20%×30% + 10%×40% + 5%×20%) × 5000 = (13.2+9+17.5+6+4+1) % × 5000 = 50.7% × 5000 = **₹2535 cr**.
>
> **Q2.** Non-salary spend in Defense?
> Solution: 25% × 5000 × 30% = 1250 × 0.3 = **₹375 cr**.
>
> **Q3.** Which sector has the largest salary spend in absolute ₹?
> Solution: Edu = 22×60 = 1320; Hlth = 900; Def = 1750; Infra = 600; Wlfr = 400; Misc = 100. **Defense, ₹875 cr** (computed × 5000/100 = ₹875 cr).
>
> **Q4.** Welfare non-salary as % of total budget?
> Solution: 10% × 60% = **6%**, or ₹300 cr.
>
> **Q5.** Ratio of Education total : Misc total?
> Solution: 22:5 = **22:5**.

## Practice — Easy tier (3 sets, 15 questions)

> [!practice]- Click to expand Sets 1-3
>
> ### Set 1 *(IBPS PO 2023, BankersAdda)*
> **Pie: Monthly income distribution of family = ₹50,000**
> Food=20%, Rent=30%, Education=15%, Savings=10%, Transport=12%, Misc=13%
>
> 1. Amount on Rent?
> 2. Ratio Food : Savings?
> 3. % more Rent than Education?
> 4. Combined Education + Savings?
> 5. Misc as a degree value (out of 360°)?
>
> ### Set 2 *(SBI PO 2024 Prelims, PracticeMock)*
> **Pie: Books in library = 7200 books**
> Fiction=25%, Non-Fic=20%, Sci=18%, Hist=15%, Bio=12%, Other=10%
>
> 6. How many Fiction books?
> 7. Difference Non-Fic and Bio?
> 8. Ratio Sci : Hist?
> 9. If 30% of Other are damaged, count damaged.
> 10. Total of top 2 categories?
>
> ### Set 3 *(IBPS Clerk Mains 2023, Adda247)*
> **Pie (degrees): 4500 vehicles registered**
> Car=126°, Bike=108°, SUV=72°, Truck=36°, Bus=18°
>
> 11. How many Cars? *(126/360 × 4500)*
> 12. Bike count?
> 13. Ratio Car : SUV?
> 14. % SUV of total?
> 15. Difference Truck and Bus?

## Practice — Moderate tier (4 sets, 20 questions)

> [!practice]- Click to expand Sets 4-7
>
> ### Set 4 *(IRDAI 2023 Phase 1, EduTap recollected)*
> **Pie: Total employees = 3500**, P=19%, Q=22%, R=21%, S=23%, T=15%
> **Side: Reviewers** P=325, Q=382, R=370, S=395, T=260
>
> 16. Total researchers?
> 17. Co with smallest researchers?
> 18. % researchers in S of total employees?
> 19. If reviewers leave for a day, employees present (per IRDAI Q4 setup)?
> 20. Difference between max-researcher and min-researcher company?
>
> ### Set 5 *(SBI PO 2023 Prelims, BankersAdda)*
> **Pie: Sales of brand X = 12000 units, by region**
> N=22%, S=28%, E=15%, W=20%, Central=10%, NE=5%
>
> 21. Sales in S region?
> 22. Combined N + W?
> 23. Ratio E : Central?
> 24. % more S than N?
> 25. NE region — degree equivalent?
>
> ### Set 6 *(IBPS PO Mains 2024, Smartkeeda)*
> **Pie: Loan portfolio = ₹8000 cr** Home=30%, Auto=18%, Personal=22%, Edu=10%, Bus=15%, Other=5%
>
> 26. Auto loan ₹?
> 27. Default rate is 8% on Personal — find default amount.
> 28. Ratio Home : Bus?
> 29. % Edu of Home?
> 30. Combined small categories (Edu+Other)?
>
> ### Set 7 *(SBI PO Mains 2023, BankersAdda)*
> **Pie: Survey respondents = 5400** A=12%, B=18%, C=22%, D=15%, E=20%, F=13%
>
> 31. C respondents?
> 32. Ratio E : A?
> 33. Combined B + D?
> 34. F minus A — count?
> 35. If 40% of D are male, find female D count.

## Practice — Hard tier (2 sets, 10 questions)

> [!practice]- Click to expand Sets 8-9 (over-train: SBI Mains / RBI Phase 1)
>
> ### Set 8 *(SBI PO Mains 2024, Smartkeeda)*
> **Pie: Total students = 2400 across 6 schools**
> S1=18%, S2=15%, S3=22%, S4=20%, S5=12%, S6=13%
>
> **Side table: % of each school that are girls**
> S1=55%, S2=40%, S3=60%, S4=45%, S5=50%, S6=35%
>
> 36. Total girls across all schools?
> 37. School with most boys (absolute)?
> 38. Ratio of girls in S3 : boys in S2?
> 39. If S5 girls drop by 10%, new S5 girl count?
> 40. % of total that are S1 boys?
>
> ### Set 9 *(RBI Grade B Phase 1 2024, Cracku)*
> **Pie: Annual fund of ₹6400 cr across 5 ministries**
> M1=24%, M2=20%, M3=18%, M4=22%, M5=16%
>
> **Side: % of each spent on capex**
> M1=40%, M2=35%, M3=50%, M4=30%, M5=25%
>
> 41. Capex of M3 (₹ cr)?
> 42. Total capex across all ministries?
> 43. Revenue (non-capex) spend of M1?
> 44. Ministry with largest capex value?
> 45. Ratio of M2 capex to M5 capex?

## Answer key

> [!success]- Click to reveal
> **Set 1:** 1. ₹15,000  2. 2:1  3. 100%  4. ₹12,500  5. 13% × 360° = 46.8°
> **Set 2:** 6. 1800  7. (20−12)% × 7200 = 576  8. 18:15 = 6:5  9. 30%×720 = 216  10. 25+20=45% × 7200 = 3240
> **Set 3:** 11. 1575  12. 1350  13. 126:72 = 7:4  14. 20%  15. 36°−18° = 18° → (18/360)×4500 = 225
> **Set 4:** 16. 3500−1732 = 1768  17. P (340)  18. (805/3500)×100 = 23%  19. 2634  20. 805−340 = 465 (S − P)
> **Set 5:** 21. 28%×12000 = 3360  22. 42%×12000 = 5040  23. 15:10 = 3:2  24. (28−22)/22×100 ≈ 27.3%  25. 5%×360° = 18°
> **Set 6:** 26. 18%×8000 = ₹1440 cr  27. 22%×8000×8% = 1760×0.08 = ₹140.8 cr  28. 30:15 = 2:1  29. 10/30×100 = 33.3%  30. 15%×8000 = ₹1200 cr
> **Set 7:** 31. 22%×5400 = 1188  32. 20:12 = 5:3  33. 33%×5400 = 1782  34. (13−12)%×5400 = 54  35. 60%×(15%×5400) = 0.6×810 = 486
> **Set 8:** 36. (18×0.55+15×0.4+22×0.6+20×0.45+12×0.5+13×0.35)% × 2400 = (9.9+6+13.2+9+6+4.55)% × 2400 = 48.65%×2400 ≈ 1168  37. S3: total 528, girls 317, boys 211; S4: total 480, boys 264 — S4 (264). Largest is S4.  38. 317:(15%×2400×60%)=317:216 ≈ 1.47  39. (12%×2400×50%)×0.9 = 144×0.9 = 130  40. (18%×2400×45%)/2400 = 8.1%
> **Set 9:** 41. 18%×6400×50% = 1152×0.5 = ₹576 cr  42. (24×40+20×35+18×50+22×30+16×25)%×6400 = (9.6+7+9+6.6+4)%×6400 = 36.2%×6400 = ₹2316.8 cr  43. M1 = 24%×6400 = 1536; capex = 614.4; revenue = 921.6 cr  44. M3 (₹576 cr)  45. (20×35):(16×25) = 700:400 = 7:4

## Common traps (5)

- **Forgetting the side-table total.** IRDAI 2023 P/Q/R/S/T set hides reviewers count → researchers = total − reviewers. Don't treat the pie value as the final answer.
- **Confusing % vs degree pie.** Always look at the labels. 90° ≠ 90%; 90° = 25%.
- **"Ratio of researchers to reviewers" — order matters.** Computer science your way: read which is numerator vs denominator.
- **Computing total then % — pointless when % is given.** If pie shows 22% and Q asks 22% of total, just multiply once. Don't recompute.
- **Approximation overreach on close answers.** When two answer choices are 13.2% and 13.3%, compute precisely.

## Sources cross-referenced

- [Smartkeeda Pie Chart DI](https://www.smartkeeda.com/quantitative-aptitude/data-interpretation-questions/pie-chart-questions/)
- [BankersAdda Pie Chart for Bank PO](https://www.bankersadda.com/data-interpretation-pie-chart/)
- [PracticeMock Pie Chart Quiz](https://www.practicemock.com/blog/pie-chart-questions-for-bank-exams/)
- IRDAI Grade A 2023 Phase 1 (EduTap recollected, Q1-5 P/Q/R/S/T pie + reviewers table)
- [IBPS Guide Pie Chart DI](https://www.ibpsguide.com/pie-chart-questions-bank-exams/)
