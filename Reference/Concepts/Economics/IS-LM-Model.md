---
subject: Economics
topic: IS-LM Model
subtopics:
  - IS Curve Derivation
  - LM Curve Derivation
  - IS-LM Equilibrium
  - Shifts in IS Curve
  - Shifts in LM Curve
  - Fiscal Policy Effects via IS-LM
  - Monetary Policy Effects via IS-LM
  - Interest Rate Elasticity
  - Crowding Out Effect
exams: [SEBI, RBI, NABARD, IRDAI]
pyq_count: 8
priority: critical
last_reviewed: null
source: merged

irdai_probability: medium
sebi_probability: high
answer_practiced: false
---
# IS-LM Model

## Quick Summary
The IS-LM model integrates the goods market (IS) and money market (LM) to simultaneously determine income and interest rate. Developed by Hicks-Hansen from Keynesian theory. This is the analytical framework that explains how fiscal and monetary policy affect the economy. SEBI and PFRDA have directly tested IS-LM curve shifts, variables, and slope characteristics. 8 PYQs make this one of the most tested macro topics.

## Core Concepts

### IS Curve (Investment-Saving / Goods Market Equilibrium)
- Shows all combinations of interest rate (r) and income (Y) where the **goods market is in equilibrium** (I = S or Y = C + I + G)
- **Downward sloping**: higher interest rate reduces investment, reducing income
- **Variables**: Interest rate (Y-axis) and Income (X-axis)

**Derivation logic**:
1. Interest rate rises -> Investment falls (I is negatively related to r)
2. Investment falls -> AD falls -> Equilibrium income falls (via multiplier)
3. Higher r corresponds to lower Y -> downward slope

### IS Curve Shifts
| Shift Direction | Caused By |
|---|---|
| **Rightward (expansionary)** | Increase in G, decrease in T, increase in autonomous C or I, increase in exports |
| **Leftward (contractionary)** | Decrease in G, increase in T, decrease in autonomous spending, increase in imports |

### LM Curve (Liquidity-Money / Money Market Equilibrium)
- Shows all combinations of interest rate (r) and income (Y) where the **money market is in equilibrium** (Md = Ms)
- **Upward sloping**: higher income increases transactions demand for money, requiring higher interest rate to maintain equilibrium
- **Variables**: Interest rate (Y-axis) and Income (X-axis)

**Derivation logic**:
1. Income rises -> Transactions demand for money rises
2. With fixed money supply, excess demand for money pushes interest rate up
3. Higher Y corresponds to higher r -> upward slope

### LM Curve Shifts
| Shift Direction | Caused By |
|---|---|
| **Rightward (expansionary)** | Increase in money supply (Ms) |
| **Leftward (contractionary)** | Decrease in money supply (Ms), increase in money demand |

**SEBI Phase 1 2022 direct question**: "LM curve shifts right when money supply is increased" -- CORRECT

### Slope of LM Curve
- **Steep LM**: LOW interest rate elasticity of money demand (money demand not very responsive to interest rate changes)
- **Flat LM**: HIGH interest rate elasticity of money demand
- **SEBI trap**: "High interest rate elasticity leads to STEEP LM curve" -- this is INCORRECT (high elasticity = flat LM)

### IS-LM Equilibrium
- Intersection of IS and LM curves determines:
  - **Equilibrium income (Y*)**
  - **Equilibrium interest rate (r*)**
- Both goods market AND money market are in equilibrium simultaneously

### Fiscal Policy in IS-LM Framework
- **Expansionary fiscal policy** (increase G or decrease T):
  - IS curve shifts RIGHT
  - Income rises, interest rate rises
  - But: higher interest rate "crowds out" some private investment
  - Net effect on income depends on degree of crowding out

### Monetary Policy in IS-LM Framework
- **Expansionary monetary policy** (increase Ms):
  - LM curve shifts RIGHT
  - Income rises, interest rate falls
  - Lower interest rate stimulates investment

### Special Cases
| Case | IS-LM Configuration | Policy Implication |
|---|---|---|
| **Liquidity Trap** | LM curve perfectly horizontal (flat) | Monetary policy ineffective; only fiscal policy works |
| **Classical Case** | LM curve perfectly vertical (steep) | Fiscal policy ineffective (complete crowding out); only monetary policy works |
| **Investment Trap** | IS curve perfectly vertical | Monetary policy ineffective (investment insensitive to interest rate) |

### Crowding Out Effect
- When government increases spending (G), IS shifts right
- Income rises -> money demand rises -> interest rate rises
- Higher interest rate reduces private investment
- **Partial crowding out**: income still rises but less than full multiplier effect
- **Complete crowding out**: if LM is vertical (classical case), income unchanged

## Key Comparisons

| Feature | IS Curve | LM Curve |
|---|---|---|
| Market | Goods market | Money market |
| Slope | Downward | Upward |
| Equilibrium condition | S = I (or Y = AD) | Md = Ms |
| Fiscal policy | Shifts IS | No direct effect |
| Monetary policy | No direct effect | Shifts LM |
| Variables on axes | r (Y-axis), Y (X-axis) | r (Y-axis), Y (X-axis) |

| Policy | IS Shift | LM Shift | Y Effect | r Effect |
|---|---|---|---|---|
| Increase G | Right | -- | Rises | Rises |
| Decrease T | Right | -- | Rises | Rises |
| Increase Ms | -- | Right | Rises | Falls |
| Decrease Ms | -- | Left | Falls | Rises |

## PYQ Patterns
- **SEBI Phase 1 2022**: "Which statement about LM curve is NOT correct?" -- Answer: "High interest rate elasticity leads to steep LM curve" (INCORRECT -- it leads to FLAT LM)
- **PFRDA Phase 1 2021**: "Variables of IS curve?" -- Answer: Income and Interest Rate (or Savings and Income)
- **PFRDA Phase 2 2022**: "Rightward shift in IS-LM in which situation?" -- tested shift conditions
- **Pattern**: Slope characteristics, shift conditions, and incorrect statement identification
- **Total PYQs**: 8 (tied with National Income and Money Supply for highest macro count)

## Active Recall
1. Why is the IS curve downward sloping?
2. What causes the LM curve to shift rightward?
3. If the government increases spending, what happens to IS, income, and interest rate?
4. What is the liquidity trap in IS-LM terms and why is monetary policy ineffective there?
5. What does "crowding out" mean and when is it complete?

## Related Concepts
- [[Money-Supply-and-Demand]] (LM curve derived from money market)
- [[Classical-vs-Keynesian]] (IS-LM formalizes Keynesian framework)
- [[Consumption-Investment-and-Multiplier]] (investment function feeds into IS curve)
- [[Monetary-Policy]] (monetary policy works through LM shifts)
- [[Fiscal-Policy]] (fiscal policy works through IS shifts)

## Exam Relevance

| Exam | Relevance | Phase | Notes |
|---|---|---|---|
| SEBI | Critical | Phase 1 + 2 | Curve properties, shifts, incorrect statements |
| RBI | Critical | Phase 2 | Full analytical framework |
| NABARD | High | Phase 1 | Basic IS-LM concepts |
| IRDAI | High | Phase 1 | Shift conditions |
