---
topic: data_interpretation
subtype: line_single
priority: high
status: not_started
last_session: 
total_attempted: 0
correct_count: 0
avg_time_seconds: 
created: 2026-05-10
---

# Single Line Graph DI

> **Parent:** [[_index|Data Interpretation]] | **Time target:** ~50-75 sec/problem after set setup
> **Frequency:** ~8% of DI questions in IBPS PO + SBI PO + IRDAI 2022-2025
> **Difficulty:** Easy → Moderate → Hard

## Status checklist
- [ ] Concept read
- [ ] 5 worked example sets solved
- [ ] Easy tier (3 sets, 15 problems) — Score: __ / 15
- [ ] Moderate tier (4 sets, 20 problems) — Score: __ / 20
- [ ] Hard tier (2 sets, 10 problems) — Score: __ / 10
- [ ] **Subtype mastered** (40/45 correct)

## The shortcut

**Line graph = trend over time/sequence.** Each data point on the line corresponds to a category on x-axis. Same data structure as single-bar — just visualized as a curve. Problems = same problem types, slightly different reading task.

**Routine:**
1. **Read y-axis scale + units.** Same as bar.
2. **Spot trend visually:** rising / falling / volatile / stable. Saves time on max/min Qs.
3. **For YoY/QoQ growth Qs** — most common Q type — compute (new − old) / old × 100. The "old" = previous period.

**Common Q types:**
- Total / Average across periods
- Highest / Lowest / Trend direction
- % growth between two periods (always check which is base year)
- Ratio between two specific points
- "If next period grows by X%, find next-period value" (extension Q)

**Spotting growth:**
- Doubling = 100% growth
- Halving = 50% drop
- Multiplied by 1.5 = 50% growth
- Use 10/20/25/33/50% as anchors → quickly approximate

**Why it works:** Line graph data is one-dimensional (just like single-bar). The visual continuity helps spot trends but the math is identical to bar.

## Worked example sets (5)

> [!example] Set 1 (Easy)
> **Line: Annual revenue (₹ cr) of company X over 6 years**
> 2018: 240, 2019: 280, 2020: 320, 2021: 350, 2022: 410, 2023: 460
>
> **Q1.** Total revenue across 6 years? Solution: 240+280+320+350+410+460 = **₹2060 cr**.
> **Q2.** Average annual revenue? Solution: 2060/6 ≈ **₹343.3 cr**.
> **Q3.** Year with highest YoY growth?
> Solution: 2019: (280−240)/240=16.7%; 2020: 14.3%; 2021: 9.4%; 2022: 17.1%; 2023: 12.2%. **2022 (17.1%)**.
> **Q4.** % growth 2018 to 2023? Solution: (460−240)/240 × 100 ≈ **91.67%**.
> **Q5.** If 2024 grows by 15%, find 2024 revenue. Solution: 460 × 1.15 = **₹529 cr**.

> [!example] Set 2 (Easy)
> **Line: Items produced ('000 units) Jan-Jun**
> Jan=18, Feb=22, Mar=20, Apr=26, May=24, Jun=30
>
> **Q1.** Total H1 production? Solution: 140 ('000 units).
> **Q2.** Best month? Solution: Jun (30).
> **Q3.** % drop Apr to May? Solution: (26−24)/26 × 100 = **7.69%**.
> **Q4.** Avg monthly? Solution: 140/6 ≈ **23.33** ('000).
> **Q5.** Ratio Jan : Jun? Solution: 18:30 = **3:5**.

> [!example] Set 3 (Moderate)
> **Line: Marks (avg) of class across 5 subjects**
> Math=72, Sci=68, Eng=78, Hindi=65, SocSci=70
>
> **Q1.** Total marks across all subjects? Solution: 353.
> **Q2.** Avg across all? Solution: 70.6.
> **Q3.** Subject with highest avg? Solution: English (78).
> **Q4.** Math is what % more than Hindi? Solution: (72−65)/65 × 100 ≈ **10.77%**.
> **Q5.** % less is SocSci than Eng? Solution: (78−70)/78 × 100 ≈ **10.26%**.

> [!example] Set 4 (Moderate)
> **Line: Stock price (₹) over 5 trading days**
> Mon=240, Tue=265, Wed=255, Thu=280, Fri=290
>
> **Q1.** Highest single-day gain (₹)? Solution: Thu→Fri: 290−280=10; Wed→Thu: 25; Tue→Wed: −10; Mon→Tue: 25. **Wed→Thu or Mon→Tue (₹25)**.
> **Q2.** % change Mon to Fri? Solution: (290−240)/240 × 100 ≈ **20.83%**.
> **Q3.** Avg price across 5 days? Solution: 1330/5 = **₹266**.
> **Q4.** Was price higher on Thu or Tue? By how much? Solution: Thu (280) > Tue (265), by **₹15**.
> **Q5.** If price grew 5% on Sat, find Sat closing. Solution: 290 × 1.05 = **₹304.5**.

> [!example] Set 5 (Hard)
> **Line: Insurance premium collected (₹ cr) by Co. X over 6 years**
> 2018=580, 2019=620, 2020=560, 2021=720, 2022=850, 2023=920
>
> **Q1.** % drop in COVID year (2020)? Solution: (560−620)/620 × 100 = −9.68% → **9.68% drop**.
> **Q2.** Recovery growth (2021 over 2020)? Solution: (720−560)/560 × 100 ≈ **28.57%**.
> **Q3.** CAGR-like overall growth 2018→2023? Solution: (920/580 − 1) × 100 = **58.62%** (5-year).
> **Q4.** Year with highest absolute YoY increase (₹ cr)?
> Solution: ΔY: 40, −60, 160, 130, 70. Max = **2021 (+₹160 cr over 2020)**.
> **Q5.** Avg annual premium across 6 years? Solution: (580+620+560+720+850+920)/6 = 4250/6 ≈ **₹708.3 cr**.

## Practice — Easy tier (3 sets, 15 questions)

> [!practice]- Click to expand Sets 1-3
>
> ### Set 1 *(IBPS PO 2023, BankersAdda)*
> **Line: Cars sold by dealer X over Mon-Fri**
> Mon=18, Tue=24, Wed=22, Thu=30, Fri=26
>
> 1. Total cars sold for the week?
> 2. Average daily?
> 3. Day with highest sales?
> 4. % more on Thu vs Mon?
> 5. Ratio Tue : Fri?
>
> ### Set 2 *(IBPS Clerk 2024, Adda247)*
> **Line: Petrol price (₹/L) over 6 months**
> Jan=98, Feb=102, Mar=100, Apr=105, May=108, Jun=112
>
> 6. Highest price month?
> 7. % growth Jan to Jun?
> 8. Avg price across 6 months?
> 9. Month with biggest drop?
> 10. Difference Jun − Jan?
>
> ### Set 3 *(SBI PO Prelims 2023, PracticeMock)*
> **Line: Tourist arrivals ('000) at park over 6 days**
> D1=12, D2=18, D3=14, D4=22, D5=20, D6=26
>
> 11. Total arrivals?
> 12. Avg per day?
> 13. Day-on-day biggest jump?
> 14. % growth D1 to D6?
> 15. Ratio D1 : D5?

## Practice — Moderate tier (4 sets, 20 questions)

> [!practice]- Click to expand Sets 4-7
>
> ### Set 4 *(IBPS PO Mains 2023, BankersAdda)*
> **Line: Profit (₹ lakh) of company over 6 quarters**
> Q1=42, Q2=48, Q3=45, Q4=58, Q5=62, Q6=70
>
> 16. Total profit across 6 quarters?
> 17. % growth Q1 to Q6?
> 18. Quarter with highest QoQ growth?
> 19. Avg quarterly profit?
> 20. If Q7 grows 12% over Q6, find Q7.
>
> ### Set 5 *(SBI PO 2024 Prelims, Smartkeeda)*
> **Line: Monthly app downloads ('000) Jan-Jun**
> Jan=120, Feb=180, Mar=160, Apr=240, May=220, Jun=300
>
> 21. Total downloads H1 ('000)?
> 22. Highest growth month?
> 23. % growth Jan→Jun?
> 24. Avg monthly?
> 25. Ratio Apr : Mar?
>
> ### Set 6 *(IRDAI 2023 Phase 1 style)*
> **Line: Insurance claims paid (₹ cr) over 5 years**
> 2019=240, 2020=320, 2021=380, 2022=420, 2023=480
>
> 26. Total claims paid?
> 27. % growth 2019→2023?
> 28. Year of highest absolute YoY growth?
> 29. Avg per year?
> 30. If 2024 grows 12%, find 2024 value.
>
> ### Set 7 *(RBI Grade B 2023, Cracku)*
> **Line: GDP growth rate (%) over 8 years**
> 2016=7.4, 2017=8.0, 2018=6.8, 2019=4.2, 2020=−6.6, 2021=8.7, 2022=7.0, 2023=7.4
>
> 31. Year with highest growth?
> 32. Year with contraction?
> 33. Avg growth rate?
> 34. Difference highest minus lowest year?
> 35. % point change 2016→2023?

## Practice — Hard tier (2 sets, 10 questions)

> [!practice]- Click to expand Sets 8-9 (over-train: SBI Mains / RBI Phase 1)
>
> ### Set 8 *(SBI PO Mains 2024, BankersAdda)*
> **Line: Sales (₹ lakh) of brand X over 8 quarters**
> Q1=240, Q2=280, Q3=260, Q4=320, Q5=380, Q6=350, Q7=420, Q8=480
>
> 36. Total 8-quarter sales?
> 37. CAGR Q1→Q8 (approx, treat 7 periods)?
> 38. Quarter with biggest drop?
> 39. Avg of 4 best quarters?
> 40. % more Q8 than Q1?
>
> ### Set 9 *(RBI Grade B Phase 1 2024, EduTap)*
> **Line: Foreign exchange reserves (US$ bn) at month-end**
> Jan=585, Feb=590, Mar=605, Apr=612, May=628, Jun=640, Jul=635, Aug=648
>
> 41. Highest month?
> 42. % growth Jan→Aug?
> 43. Avg monthly reserves?
> 44. Month-on-month biggest drop?
> 45. If Sep grows by 1.5%, find Sep value.

## Answer key

> [!success]- Click to reveal
> **Set 1:** 1. 120  2. 24  3. Thu (30)  4. (30−18)/18×100 = 66.67%  5. 24:26 = 12:13
> **Set 2:** 6. Jun (112)  7. (112−98)/98×100 ≈ 14.29%  8. (98+102+100+105+108+112)/6 = 625/6 ≈ 104.17  9. Mar drop of ₹2 (Feb→Mar)  10. ₹14
> **Set 3:** 11. 112 ('000)  12. 18.67  13. D5→D6: +6  14. (26−12)/12×100 = 116.67%  15. 12:20 = 3:5
> **Set 4:** 16. ₹325 lakh  17. (70−42)/42×100 = 66.67%  18. Q4: (58−45)/45=28.9%  19. ₹54.17 lakh  20. 70 × 1.12 = ₹78.4 lakh
> **Set 5:** 21. 1220  22. Jun (+80) or Apr (+80) tied; Apr→Jun absolute jumps both 80; pick Jun (300)  23. 150%  24. 203.33  25. 240:160 = 3:2
> **Set 6:** 26. ₹1840 cr  27. (480−240)/240×100 = 100%  28. 2020: +80 (largest)  29. ₹368 cr  30. 480 × 1.12 = ₹537.6 cr
> **Set 7:** 31. 2021 (8.7%)  32. 2020 (−6.6%)  33. (7.4+8.0+6.8+4.2−6.6+8.7+7.0+7.4)/8 = 42.9/8 = 5.36%  34. 8.7−(−6.6) = 15.3 pp  35. 7.4−7.4 = 0 pp
> **Set 8:** 36. ₹2730 lakh  37. (480/240)^(1/7) − 1 ≈ 10.4%  38. Q5→Q6: −30  39. (480+420+380+320)/4 = 400  40. 100%
> **Set 9:** 41. Aug (648)  42. (648−585)/585×100 ≈ 10.77%  43. (585+590+605+612+628+640+635+648)/8 = 4943/8 ≈ 617.88  44. Jun→Jul: −5  45. 648 × 1.015 ≈ 657.72

## Common traps (5)

- **Confusing % point vs % change.** GDP from 7% to 8% = 1 pp increase, but 14.3% growth in the rate.
- **Approximation on close lines.** When two adjacent points look similar, read precisely.
- **Negative growth** — when YoY is negative (drop), the formula still applies; sign carries through.
- **Misreading scale gridlines** — chart with 50/100/150 vs 25/50/75 — confirm before reading.
- **Ignoring x-axis labels** — sometimes years skip (e.g., 2018, 2020, 2022) — don't assume consecutive.

## Sources cross-referenced

- [BankersAdda Line Graph DI](https://www.bankersadda.com/line-graph-data-interpretation/)
- [Smartkeeda Line Chart Questions](https://www.smartkeeda.com/quantitative-aptitude/data-interpretation-questions/line-chart-questions/)
- [PracticeMock Line Graph DI](https://www.practicemock.com/blog/line-graph-data-interpretation/)
- [IBPS Guide Line Graph DI](https://www.ibpsguide.com/line-graph-data-interpretation/)
- [Cracku RBI Grade B Line DI](https://cracku.in/rbi-grade-b-previous-papers)
