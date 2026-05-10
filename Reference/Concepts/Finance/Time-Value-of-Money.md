---
subject: Finance
topic: Time Value of Money
subtopics:
  - Present Value & Future Value
  - Simple & Compound Interest
  - Compounding Frequency
  - Continuous Compounding
  - Annuities (Ordinary & Due)
  - PV/FV Factors & Tables
  - Rule of 72, 114, 144
  - Effective Interest Rate (EIR)
exams: [SEBI, RBI, NABARD, IRDAI]
pyq_count: 4
priority: high
last_reviewed: null
source: merged

irdai_probability: low
sebi_probability: medium
answer_practiced: false
---
# Time Value of Money

## Quick Summary
Money today is worth more than the same amount in the future due to investment opportunity, risk, inflation, and consumption preference. TVM is the foundation for bond pricing, annuity valuation, and project appraisal. Exam questions are calculation-heavy -- know the formulas and the shortcut rules cold.

## Core Concepts

### Why Money Has Time Value
1. **Investment Opportunities** -- money today can be deployed in stocks, bonds, deposits
2. **Risk & Uncertainty** -- future money carries default/non-receipt risk
3. **Inflation** -- purchasing power erodes over time
4. **Consumption Preference** -- individuals prefer present consumption

### Present Value (PV) & Future Value (FV)
- **FV = PV x (1 + r)^n** (Compounding: PV -> FV)
- **PV = FV / (1 + r)^n** (Discounting: FV -> PV)
- Compounding = journey forward; Discounting = journey backward

### Simple vs Compound Interest
| Aspect | Simple Interest | Compound Interest |
|--------|----------------|-------------------|
| Formula | SI = P x R x T / 100 | A = P x (1 + r)^t |
| Interest on | Principal only | Principal + accumulated interest |
| Growth | Linear | Exponential |
| Exam note | Rarely tested alone | Core formula for all TVM questions |

### Compounding Frequency
When interest compounds m times per year:
- **A = P x (1 + r/m)^(m x t)**
- Semi-annual: m=2; Quarterly: m=4; Monthly: m=12
- Higher frequency -> slightly higher final amount

### Continuous Compounding
- **A = P x e^(rt)** where e = 2.71828
- Theoretical upper limit of compounding

### Annuities
An annuity = series of equal cash flows at regular intervals.

| Type | Timing | FV Shortcut |
|------|--------|-------------|
| Ordinary Annuity | End of period | FV = C x [(1+i)^n - 1] / i |
| Annuity Due | Beginning of period | FV = Ordinary FV x (1+i) |

**PV of Ordinary Annuity** = C x [1 - (1+i)^(-n)] / i
**PV of Annuity Due** = PV of Ordinary x (1+i)

### Quick Doubling/Tripling Rules
| Rule | Use | Formula |
|------|-----|---------|
| Rule of 72 | Time to double | Years = 72 / Rate |
| Rule of 114 | Time to triple | Years = 114 / Rate |
| Rule of 144 | Time to quadruple | Years = 144 / Rate |

### Effective Interest Rate (EIR)
EIR = (1 + r/m)^m - 1
Also called Annual Equivalent Rate (AER) or Annual Percentage Yield (APY). Accounts for compounding effect on nominal rate.

## Key Comparisons (tables)

| Concept | Compounding | Discounting |
|---------|------------|-------------|
| Direction | PV -> FV | FV -> PV |
| Purpose | Find future worth | Find present worth |
| Rate called | Interest rate | Discount rate |
| Use case | Savings growth | Project valuation, bond pricing |

## PYQ Patterns
- **Total PYQs: 4** (all RBI Grade B Phase 2, 2017)
- Zero questions from SEBI or PFRDA on this topic
- **Pattern**: Calculation-based -- Rule of 72/144, FV of annuity using factor tables, compound interest rate finding
- **Trap**: Rule of 144 for quadrupling (not Rule of 72) -- Q2 tested this
- **Exam tip**: Questions give you the annuity factor directly -- just multiply C x Factor

## Active Recall
1. What is the formula for FV under continuous compounding?
2. Using Rule of 72, how many years to double Rs 1000 at 8%?
3. What distinguishes Annuity Due from Ordinary Annuity in terms of timing and FV formula?
4. If compounding frequency increases from annual to quarterly, what happens to the effective rate?
5. A deposit of Rs 250 becomes Rs 1000 in 16 years -- which Rule applies and what is the rate?

## Related Concepts
- [[Bonds]] -- Bond pricing uses PV of annuity (coupons) + PV of face value
- [[Derivatives-Options]] -- Black-Scholes uses continuous compounding
- [[Inflation]] -- Real vs nominal interest rate adjustment

## Exam Relevance

| Exam | Frequency | Phase | Depth |
|------|-----------|-------|-------|
| RBI Grade B | Medium (4 Qs in 2017) | Phase 2 | Numerical calculations |
| SEBI Grade A | Not asked yet | - | May appear as bond pricing sub-component |
| PFRDA | Not asked yet | - | Low priority standalone |
| NABARD | Low | Phase 2 | Basic conceptual |
