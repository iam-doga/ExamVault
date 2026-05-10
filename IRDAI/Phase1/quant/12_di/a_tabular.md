---
topic: data_interpretation
subtype: tabular
priority: high
status: not_started
last_session: 
total_attempted: 0
correct_count: 0
avg_time_seconds: 
created: 2026-05-10
---

# Tabular DI (Rows × Columns)

> **Parent:** [[_index|Data Interpretation]] | **Time target:** ~60-90 sec/problem after set setup
> **Frequency:** ~18% of DI questions in IBPS PO + SBI PO + IRDAI 2022-2025 (highest single subtype)
> **Difficulty:** Easy → Moderate → Hard

## Status checklist
- [ ] Concept read
- [ ] 5 worked example sets solved
- [ ] Easy tier (3 sets, 15 problems) — Score: __ / 15
- [ ] Moderate tier (4 sets, 20 problems) — Score: __ / 20
- [ ] Hard tier (2 sets, 10 problems) — Score: __ / 10
- [ ] **Subtype mastered** (40/45 correct)

## The shortcut

**Tabular DI is the cleanest DI format** — data is already in rows/columns; no decoding needed. The trap is **getting lost in numbers**. Three habits make tabular DI fast:

1. **Read the column headers + footnote BEFORE looking at numbers.** 60% of tabular DI sets hide the master ratio, total, or "missing column" formula in the note (e.g., "Total = Digital + Analog + Smart" → IRDAI 2024). Knowing the formula lets you compute the missing slot instantly.
2. **Underline the question keywords first** ("ratio", "total", "more than", "%"). Then jump only to the relevant cells. Don't digest the whole table — extract.
3. **Approximate ruthlessly.** 28% of 2000 → 30% × 2000 = 600 → adjust down ~40 → 560. Bank PO answer choices are spaced wide enough.

**90% of tabular DI** = (a) sum a row/column, (b) compute % or ratio between two cells, (c) apply a "X% more than" / "1/n less than" rule from a follow-up question to extend the table by one row.

**ADHD trap:** brain wants to compute every cell. Don't. Read each Q, hit only the cells you need, move on.

## Worked example sets (5)

> [!example] Set 1 (Easy) — IRDAI 2024 Phase 1 PYQ-style
> **Data: Digital/Analog/Smart watch users across 5 companies**
> | Company | % Digital | Analog (count) | Total Working |
> |---|---|---|---|
> | A | 28% | 640 | 2000 |
> | B | 25% | 700 | 1520 |
> | C | 18% | 860 | 2400 |
> | D | 20% | 600 | 1400 |
> | E | 34% | 496 | 1600 |
>
> **Note: Total = Digital + Analog + Smart**
>
> **Q1.** Find smart watch users in Company A.
> Solution: Digital = 28% × 2000 = 560. Smart = 2000 − 560 − 640 = **800**.
>
> **Q2.** Analog in B is what % of total in D?
> Solution: 700/1400 × 100 = **50%**.
>
> **Q3.** Ratio of Smart in A to Analog in D.
> Solution: Smart_A = 800 (from Q1). 800 : 600 = **4:3**.
>
> **Q4.** Find total Smart users across all 5 companies.
> Solution: Compute Digital column first (28%×2000, 25%×1520, 18%×2400, 20%×1400, 34%×1600 = 560, 380, 432, 280, 544 → sum = 2196). Total Analog = 640+700+860+600+496 = 3296. Grand total = 2000+1520+2400+1400+1600 = 8920. Smart = 8920 − 2196 − 3296 = **3428**.
>
> **Q5.** Average of Digital users across all 5 companies?
> Solution: 2196 / 5 = **439.2**.

> [!example] Set 2 (Easy) — Sports goods sold across 4 stores
> | Store | Bats | Balls | Gloves |
> |---|---|---|---|
> | P | 120 | 240 | 80 |
> | Q | 180 | 200 | 100 |
> | R | 150 | 300 | 90 |
> | S | 90 | 150 | 60 |
>
> **Q1.** Total balls sold? Solution: 240+200+300+150 = **890**.
> **Q2.** Ratio of bats to gloves at Store Q. Solution: 180:100 = **9:5**.
> **Q3.** Bats at P are what % of bats at R? Solution: 120/150 × 100 = **80%**.
> **Q4.** Average gloves per store? Solution: (80+100+90+60)/4 = 330/4 = **82.5**.
> **Q5.** By how much do total items at R exceed total at S? Solution: (150+300+90) − (90+150+60) = 540 − 300 = **240**.

> [!example] Set 3 (Moderate)
> **Sales of 5 brands across 3 cities (in '000 units)**
> | Brand | Mumbai | Delhi | Kolkata |
> |---|---|---|---|
> | A | 24 | 30 | 18 |
> | B | 32 | 28 | 22 |
> | C | 20 | 36 | 28 |
> | D | 40 | 24 | 16 |
> | E | 18 | 22 | 30 |
>
> **Q1.** Brand contributing highest in Delhi? Solution: max(30,28,36,24,22) = **C (36)**.
> **Q2.** Total sales of B across all cities? Solution: 32+28+22 = **82** (i.e., 82,000).
> **Q3.** Mumbai vs Kolkata total — which is higher and by how much? Solution: Mumbai = 134, Kolkata = 114. Mumbai higher by **20**.
> **Q4.** If Brand F's Delhi sales are 25% more than C's, find F's Delhi sales. Solution: 36 × 1.25 = **45**.
> **Q5.** Ratio of A's total to D's total. Solution: A = 72, D = 80. **9:10**.

> [!example] Set 4 (Moderate-Hard)
> **Loans disbursed by 4 banks (in ₹ crore)**
> | Bank | Home | Auto | Personal | Education |
> |---|---|---|---|---|
> | SBI | 240 | 80 | 60 | 40 |
> | HDFC | 180 | 90 | 75 | 30 |
> | ICICI | 200 | 70 | 90 | 35 |
> | Axis | 150 | 60 | 50 | 25 |
>
> **Q1.** Bank with highest auto loan share within own portfolio? Solution: HDFC: 90/375 = 24%; SBI: 80/420 = 19%; ICICI: 70/395 = 17.7%; Axis: 60/285 = 21%. **HDFC**.
> **Q2.** Total personal loans across 4 banks. Solution: 60+75+90+50 = **275 cr**.
> **Q3.** Education loans of SBI are what % of SBI's total? Solution: 40/420 = **9.52%**.
> **Q4.** If 12% of SBI's home loans default, find default value. Solution: 12% × 240 = **28.8 cr**.
> **Q5.** Ratio of HDFC home : ICICI personal. Solution: 180:90 = **2:1**.

> [!example] Set 5 (Hard) — multi-table cross-reference (SBI Mains style)
> **Table 1: % students enrolled in 5 streams across 3 colleges**
> | College | Sci | Comm | Arts |
> |---|---|---|---|
> | X | 40% | 35% | 25% |
> | Y | 50% | 30% | 20% |
> | Z | 30% | 45% | 25% |
>
> **Table 2: Total students = X:1200, Y:1500, Z:800**
>
> **Q1.** Number of Comm students at Y? Solution: 30% × 1500 = **450**.
> **Q2.** Total Arts students across all 3 colleges. Solution: 25%×1200 + 20%×1500 + 25%×800 = 300+300+200 = **800**.
> **Q3.** Sci at X vs Sci at Z — find ratio. Solution: 480 : 240 = **2:1**.
> **Q4.** If 60% of Y's Comm are female, find male Comm at Y. Solution: 40% × 450 = **180**.
> **Q5.** Difference between max-stream and min-stream at Z? Solution: max = Comm = 360, min = Arts = 200, diff = **160**.

## Practice — Easy tier (3 sets, 15 questions)

> [!practice]- Click to expand Sets 1-3
>
> ### Set 1 *(IBPS PO 2023, BankersAdda)*
> **Marks scored by 5 students in 4 subjects (out of 100)**
> | Student | Math | Sci | Eng | Hindi |
> |---|---|---|---|---|
> | Aarav | 78 | 82 | 65 | 70 |
> | Bhavya | 65 | 70 | 80 | 75 |
> | Chetan | 90 | 85 | 72 | 68 |
> | Diya | 60 | 75 | 85 | 80 |
> | Ekta | 72 | 68 | 78 | 82 |
>
> 1. Find total marks scored by Chetan.
> 2. Average marks in English across 5 students?
> 3. Bhavya's Hindi marks are what % of Bhavya's total?
> 4. Ratio of Diya's Sci marks to Ekta's Math marks?
> 5. Who has the highest aggregate? By how much over 2nd place?
>
> ### Set 2 *(IBPS Clerk 2022, Adda247)*
> **Mobile phones sold by 4 stores (in units)**
> | Store | Samsung | Apple | OnePlus |
> |---|---|---|---|
> | P | 320 | 120 | 80 |
> | Q | 280 | 150 | 100 |
> | R | 400 | 180 | 60 |
> | S | 250 | 90 | 110 |
>
> 6. Total Apple phones sold across stores?
> 7. Samsung at R is what % of Samsung at P?
> 8. Ratio of OnePlus at P : OnePlus at S?
> 9. Average Samsung sales per store?
> 10. Which store has the lowest aggregate sales?
>
> ### Set 3 *(SBI Clerk 2024, PracticeMock)*
> **Books issued from a library (Mon-Fri)**
> | Day | Fiction | Non-fiction | Reference |
> |---|---|---|---|
> | Mon | 45 | 30 | 15 |
> | Tue | 60 | 25 | 20 |
> | Wed | 50 | 40 | 18 |
> | Thu | 70 | 35 | 22 |
> | Fri | 55 | 28 | 12 |
>
> 11. Total fiction books issued in the week?
> 12. On which day was the highest non-fiction issued?
> 13. Ratio of Mon's Fiction to Fri's Fiction?
> 14. Reference books on Thu are what % of total Thu issuance?
> 15. By how much do the total Fri issues exceed total Mon issues?

## Practice — Moderate tier (4 sets, 20 questions)

> [!practice]- Click to expand Sets 4-7
>
> ### Set 4 *(IRDAI 2024 Phase 1, EduTap recollected — Watches table)*
> **Digital/Analog/Smart watch users**
> | Co. | % Digital | Analog | Total |
> |---|---|---|---|
> | A | 28% | 640 | 2000 |
> | B | 25% | 700 | 1520 |
> | C | 18% | 860 | 2400 |
> | D | 20% | 600 | 1400 |
> | E | 34% | 496 | 1600 |
>
> 16. Find Smart watch users in Company E.
> 17. Total digital users across A, C, E?
> 18. Analog at C as % of Total at C?
> 19. If Co. F's Analog is 20% more than D's, and Digital is 48 more than C's, and Smart is 550, find total at F.
> 20. Difference between Analog at B and Smart at D? *(must compute Smart at D first)*
>
> ### Set 5 *(IBPS PO Mains 2023, BankersAdda)*
> **Production of 4 factories over 3 years (in units)**
> | Factory | 2021 | 2022 | 2023 |
> |---|---|---|---|
> | F1 | 4500 | 5200 | 6000 |
> | F2 | 3800 | 4400 | 5100 |
> | F3 | 5000 | 5500 | 5800 |
> | F4 | 4200 | 4800 | 5500 |
>
> 21. Average production of F2 across 3 years?
> 22. % growth of F1 from 2021 to 2023?
> 23. Total 2022 production across all factories?
> 24. Which factory had the highest YoY growth in 2023 over 2022?
> 25. Ratio of F3's 2021 to F4's 2023?
>
> ### Set 6 *(SBI PO 2024 Prelims, Smartkeeda)*
> **Marks of 5 candidates in 5 subjects (each /50)**
> | Cand | M1 | M2 | M3 | M4 | M5 |
> |---|---|---|---|---|---|
> | A | 35 | 40 | 28 | 42 | 38 |
> | B | 30 | 38 | 45 | 32 | 40 |
> | C | 42 | 36 | 30 | 45 | 35 |
> | D | 38 | 42 | 35 | 40 | 30 |
> | E | 28 | 32 | 38 | 36 | 42 |
>
> 26. Find total marks of B.
> 27. Highest mark in M3? In which candidate?
> 28. Average M5 across all candidates?
> 29. Ratio of A's M2 + M4 to C's M1 + M5?
> 30. Candidate with highest aggregate?
>
> ### Set 7 *(RBI Grade B 2023, Cracku)*
> **No. of branches of 5 banks across 4 zones**
> | Bank | North | South | East | West |
> |---|---|---|---|---|
> | SBI | 1200 | 1500 | 800 | 1100 |
> | PNB | 950 | 720 | 600 | 850 |
> | BOI | 800 | 900 | 700 | 750 |
> | BOB | 700 | 850 | 550 | 900 |
> | Canara | 650 | 1000 | 480 | 700 |
>
> 31. Total branches of SBI?
> 32. Which zone has the most aggregate branches across all banks?
> 33. PNB's North as % of PNB total?
> 34. Ratio of SBI East : Canara South?
> 35. If 8% of BOB's South branches are rural, find rural count.

## Practice — Hard tier (2 sets, 10 questions)

> [!practice]- Click to expand Sets 8-9 (over-train: SBI Mains / RBI Phase 1)
>
> ### Set 8 *(SBI PO Mains 2024, BankersAdda)*
> **Multi-stage table: Employees in 4 depts × 3 levels**
> | Dept | Junior | Mid | Senior |
> |---|---|---|---|
> | HR | 120 | 80 | 25 |
> | IT | 200 | 150 | 50 |
> | Mktg | 90 | 110 | 35 |
> | Fin | 80 | 90 | 40 |
>
> **Note: Each Junior earns ₹40k, Mid ₹80k, Senior ₹150k/month.**
>
> 36. Total monthly salary cost of IT dept (in ₹ lakh).
> 37. Across 4 depts, what % of all employees are Senior?
> 38. If 30% of HR Mid are female, find male Mid in HR.
> 39. Ratio of total Junior to total Senior across all depts?
> 40. By how much does IT's salary cost exceed Fin's salary cost? (in ₹ lakh)
>
> ### Set 9 *(RBI Grade B Phase 1 2024, EduTap)*
> **Cross-table — Loan disbursal across 5 banks, with default %**
> | Bank | Loan (₹ cr) | Default % | Avg ticket size (₹ lakh) |
> |---|---|---|---|
> | A | 4500 | 8% | 12 |
> | B | 3800 | 6.5% | 15 |
> | C | 5200 | 9.2% | 10 |
> | D | 4100 | 7.5% | 14 |
> | E | 3500 | 5% | 18 |
>
> 41. Bank with highest absolute default value? *(Loan × Default%)*
> 42. Approx. number of accounts at Bank C? *(Loan/ticket size, in lakh ₹ → number of accounts)*
> 43. Total default amount across all 5 banks? (in ₹ cr)
> 44. Ratio of A's loans to E's loans?
> 45. If recovery rate of defaults is 60% across all banks, find net loss across all banks (in ₹ cr).

## Answer key

> [!success]- Click to reveal
> **Set 1:** 1. 315  2. 76  3. 25.4%  4. 75:72=25:24  5. Chetan, by 20 (over Bhavya 290)
> **Set 2:** 6. 540  7. 125%  8. 8:11  9. 312.5  10. S (450)
> **Set 3:** 11. 280  12. Wed (40)  13. 9:11  14. 17.46%  15. Mon=90, Fri=95 → 5
> **Set 4:** 16. 1600−544−496 = 560  17. 560+432+544 = 1536  18. 860/2400 = 35.83%  19. Analog_F=720, Digital_F=480, Smart=550 → 1750  20. 700−(1400−280−600)=700−520=180
> **Set 5:** 21. 4433  22. (6000−4500)/4500 = 33.33%  23. 19,900  24. F1: 800/5200=15.4%; F2: 700/4400=15.9%; F3: 300; F4: 700/4800=14.6% → F2  25. 5000:5500 = 10:11
> **Set 6:** 26. 185  27. C (45)  28. 37  29. 82:77  30. C (188)
> **Set 7:** 31. 4600  32. South: 1500+720+900+850+1000=4970  33. 950/3120 = 30.4%  34. 800:1000 = 4:5  35. 68
> **Set 8:** 36. (200×40 + 150×80 + 50×150)/100 = (8000+12000+7500)/100 = ₹275 lakh  37. (25+50+35+40)/(490+430+235+210) = 150/1365 = 10.99%  38. 70% × 80 = 56  39. 490:150 ≈ 49:15  40. IT 275L − Fin (80×40+90×80+40×150)/100 = 275−164 = ₹111 lakh
> **Set 9:** 41. C: 5200×9.2% = 478.4 cr (highest)  42. 5200 cr / 10 lakh = 5200×100/10 = 52,000 accts  43. 360+247+478.4+307.5+175 = 1567.9 cr  44. 4500:3500 = 9:7  45. 40% of 1567.9 = 627.16 cr

## Common traps (5)

- **Misreading the footnote.** "Total = Digital + Analog + Smart" — if you miss this in IRDAI 2024-style sets, half the questions are unsolvable.
- **Confusing % of column vs % of row.** Q asks "what % of total" — confirm whether total = row sum or column sum.
- **Falling for "None of these" bait.** Solve precisely — IRDAI loves this option to punish approximation overreach.
- **Computing every cell first.** ADHD-tax behaviour. Read the question first, hit only what's needed.
- **Mixing up units.** ₹ cr vs ₹ lakh, '000s vs absolutes — units in headers are non-negotiable read.

## Sources cross-referenced

- [BankersAdda Tabular DI Set](https://www.bankersadda.com/data-interpretation-questions-for-bank-exams/)
- [Smartkeeda Tabular DI for SBI/IBPS PO](https://www.smartkeeda.com/quantitative-aptitude/data-interpretation-questions/)
- [PracticeMock IBPS PO DI Quiz](https://www.practicemock.com/blog/data-interpretation-questions-for-ibps-po/)
- IRDAI Grade A 2024 Phase 1 (EduTap recollected, Q10-14 watches table)
- IRDAI Grade A 2024 Phase 1 (EduTap recollected, Q2-7 bar+table hybrid)
