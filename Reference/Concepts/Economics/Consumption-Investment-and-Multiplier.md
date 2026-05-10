---
subject: Economics
topic: Consumption, Investment, and Multiplier
subtopics:
  - Keynes Consumption Function
  - APC and MPC
  - Saving Function (APS and MPS)
  - Kuznets Consumption Puzzle
  - Relative Income Theory (Duesenberry)
  - Life Cycle Theory (Modigliani)
  - Permanent Income Theory (Friedman)
  - Autonomous vs Induced Investment
  - Marginal Efficiency of Capital
  - Multiplier Effect
  - Investment Multiplier Formula
  - Paradox of Thrift
exams: [SEBI, RBI, NABARD, IRDAI]
pyq_count: 3
priority: high
last_reviewed: null
source: merged

irdai_probability: medium
sebi_probability: medium
answer_practiced: false
---
# Consumption, Investment, and Multiplier

## Quick Summary
The consumption function is the backbone of Keynesian macro. MPC and the multiplier determine how much a change in investment or government spending amplifies into income changes. The multiplier = 1/(1-MPC) is an extremely exam-friendly formula. PFRDA has tested the multiplier formula, MPC-multiplier relationship, and income-investment relationship directly.

## Core Concepts

### Keynes Consumption Function
- **C = a + bY** where:
  - C = consumption expenditure
  - a = autonomous consumption (consumption at zero income; a > 0)
  - b = MPC (Marginal Propensity to Consume; 0 < b < 1)
  - Y = income (or disposable income Y-T when taxes exist)
- As income rises, consumption rises but not by the full amount (some is saved)

### MPC and APC
- **MPC** = Change in Consumption / Change in Income = deltaC / deltaY
  - Always between 0 and 1
  - Keynes: MPC declines as income rises (rich save proportionally more)
- **APC** = Total Consumption / Total Income = C/Y
  - APC > 1 at very low incomes (dissaving)
  - APC falls as income rises
  - **APC > MPC** always (because APC includes autonomous consumption component)

### Saving Function
- **S = Y - C = Y - (a + bY) = -a + (1-b)Y**
  - -a = autonomous dissaving (negative saving at zero income)
  - (1-b) = MPS (Marginal Propensity to Save)
- **MPC + MPS = 1** always
- **APC + APS = 1** always

### MPS and APS
- **MPS** = Change in Saving / Change in Income = 1 - MPC
- **APS** = S/Y; can be negative at low incomes (dissaving)
- APS rises as income rises

### Kuznets Consumption Puzzle
- Keynes predicted APC would fall as income rises
- Simon Kuznets found empirically that **long-run APC is roughly constant**
- Short-run: APC falls with income (Keynesian prediction holds)
- Long-run: APC constant (contradicts Keynes)
- This puzzle motivated new consumption theories

### Alternative Consumption Theories

**Relative Income Theory (Duesenberry)**:
- Consumption depends on **relative income** (position in income distribution), not absolute income
- **Demonstration effect**: people imitate consumption of higher-income neighbors
- **Ratchet effect**: once consumption rises, people resist cutting it even if income falls
- Explains why APC is constant in long run

**Life Cycle Theory (Modigliani)**:
- Individuals plan consumption over entire lifetime
- Young: borrow (C > Y); Middle-aged: save (Y > C); Old: dissave (spend savings)
- Consumption depends on **lifetime wealth**, not just current income
- APC constant in long run because lifetime pattern averages out

**Permanent Income Theory (Friedman)**:
- Income = Permanent Income + Transitory Income
- Consumption depends primarily on **permanent (expected long-run) income**
- Transitory income fluctuations do NOT much affect consumption
- MPC out of permanent income is high; MPC out of transitory income is near zero

### Investment Demand
- **Autonomous Investment**: independent of income level (depends on interest rate and MEC)
- **Induced Investment**: varies with income level
- In basic Keynesian model, investment is **autonomous**

### Marginal Efficiency of Capital (MEC)
- Expected rate of profitability of a NEW capital asset over its lifetime
- Investment is **negatively related** to interest rate
  - Lower interest rate = more investment (cheaper to borrow)
  - Higher interest rate = less investment
- Investment occurs when MEC > interest rate

### The Multiplier (EXAM CRITICAL)

**Investment Multiplier** = 1 / (1 - MPC) = 1 / MPS

| MPC | MPS | Multiplier |
|---|---|---|
| 0.5 | 0.5 | 2 |
| 0.75 | 0.25 | 4 |
| 0.8 | 0.2 | 5 |
| 0.9 | 0.1 | 10 |

- **Higher MPC = Higher Multiplier**
- **Change in Income = Multiplier x Change in Investment (or Govt Spending)**
- deltaY = k x deltaI where k = 1/(1-MPC)

**How it works**: An initial injection of Rs.100 investment (with MPC = 0.8):
- Round 1: Rs.100 spent, generates Rs.100 income
- Round 2: Rs.80 spent (MPC x 100), generates Rs.80 income
- Round 3: Rs.64 spent, generates Rs.64 income
- Total: 100 + 80 + 64 + ... = 100 x (1/(1-0.8)) = Rs.500

### Paradox of Thrift
- If everyone tries to save more, aggregate demand falls
- This reduces income, which actually reduces total savings
- Increased thrift (saving) can lead to LOWER income and potentially LOWER total saving
- Keynesian argument against excessive austerity

### Three and Four Sector Multipliers
- **With taxes (lump sum T)**: Multiplier = 1/(1-MPC) -- same formula but income starts from Y-T
- **With proportional tax (t)**: Multiplier = 1/(1 - MPC(1-t))
- **With imports (m = marginal propensity to import)**: Multiplier = 1/(1 - MPC + m) = smaller multiplier due to leakage
- **Open economy with taxes**: Multiplier = 1/(1 - MPC(1-t) + m)

## Key Comparisons

| Theory | Consumption Depends On | APC in Long Run |
|---|---|---|
| Keynes | Current absolute income | Falls (contradicted by data) |
| Duesenberry (Relative) | Relative income, past habits | Constant |
| Modigliani (Life Cycle) | Lifetime wealth | Constant |
| Friedman (Permanent) | Permanent income | Constant |

## PYQ Patterns
- **PFRDA Phase 2 2021**: Multiplier formula = 1/(1-MPC) -- direct formula recall
- **PFRDA Phase 1 2022**: "Increase in MPC will result in ___ in multiplier" -- Answer: Increase
- **PFRDA Phase 1 2022**: "Relationship between income and investment" -- Answer: Positive
- **No SEBI questions** from this topic (but heavily tested in PFRDA)
- **Total PYQs**: 3

## Active Recall
1. If MPC = 0.75, what is the value of the multiplier?
2. What is the relationship between APC and MPC (which is always larger)?
3. State the Paradox of Thrift.
4. According to the Life Cycle Theory, who saves the most -- young, middle-aged, or old?
5. If investment increases by Rs.200 and MPC = 0.8, what is the total change in income?

## Related Concepts
- [[Classical-vs-Keynesian]] (consumption function is heart of Keynesian model)
- [[IS-LM-Model]] (investment and IS curve derivation)
- [[Fiscal-Policy]] (government spending multiplier)
- [[National-Income]] (expenditure method uses C, I, G, NX)

## Exam Relevance

| Exam | Relevance | Phase | Notes |
|---|---|---|---|
| SEBI | High | Phase 2 | Multiplier concepts, consumption theories |
| RBI | Critical | Phase 2 | Detailed multiplier analysis |
| NABARD | High | Phase 1 | MPC, multiplier formula |
| IRDAI | Medium | Phase 1 | Basic multiplier |
