---
subject: Finance
topic: Risk Management
subtopics:
  - Types of Risk (Systematic, Unsystematic, Credit, Market, Operational, Liquidity)
  - Beta Coefficient
  - Basel Norms (I, II, III)
  - Three Pillars of Basel III
  - Capital Adequacy Ratio (CAR/CRAR)
  - Tier 1 & Tier 2 Capital
  - Risk Measurement Tools (VaR, Stress Testing)
  - Risk Mitigation (Hedging, Diversification, Insurance)
exams: [SEBI, RBI, NABARD, IRDAI]
pyq_count: 8
priority: critical
last_reviewed: null
source: merged

irdai_probability: medium
sebi_probability: high
answer_practiced: false
---
# Risk Management

## Quick Summary
Risk management identifies, measures, and mitigates financial risks. Basel Norms (especially Basel III) and Capital Adequacy are the most heavily tested sub-topics, especially in RBI and SEBI exams. You have trading background so market risk concepts are familiar -- focus on Basel III pillars, CAR calculation, and the regulatory specifics.

## Core Concepts

### Types of Risk
| Risk Type | Description | Diversifiable? |
|-----------|-------------|---------------|
| **Systematic (Market) Risk** | Affects entire market (recession, rate changes) | No |
| **Unsystematic (Specific) Risk** | Affects individual firm/industry | Yes |
| **Credit/Default Risk** | Borrower fails to repay | - |
| **Market Risk** | Loss from market price movements | - |
| **Operational Risk** | Loss from failed processes, systems, people | - |
| **Liquidity Risk** | Cannot sell asset or meet obligations | - |
| **Interest Rate Risk** | Bond price falls when rates rise | - |
| **Reinvestment Risk** | Coupons reinvested at lower rates | - |
| **Country/Sovereign Risk** | Government default or political instability | - |

### Beta Coefficient
- Measures **stock's volatility relative to the market**
- Beta = 1: Moves with market
- Beta > 1: More volatile than market
- Beta < 1: Less volatile than market
- Beta = 0: No correlation with market
- **Used to measure systematic risk**

> **Beta measures systematic risk/market volatility** (tested RBI 2017)

### Basel Norms

#### Evolution
| Basel | Year | Focus |
|-------|------|-------|
| Basel I | 1988 | Credit risk; 8% minimum CAR |
| Basel II | 2004 | Three Pillars framework; added market + operational risk |
| Basel III | 2010 | Post-2008 crisis; stricter capital + liquidity requirements |

#### Three Pillars of Basel III
| Pillar | Name | Focus |
|--------|------|-------|
| **Pillar 1** | Minimum Capital Requirements | CAR for credit, market, operational risk |
| **Pillar 2** | Supervisory Review Process | Supervisors ensure banks hold adequate capital |
| **Pillar 3** | Market Discipline | Public disclosure requirements for transparency |

> **Three pillars: Capital Requirement, Supervisory Review, Market Discipline** (tested RBI 2018)

#### Risks Covered Under Basel
- **Credit Risk** + **Market Risk** + **Operational Risk**
- Note: **Liquidity Risk** is addressed separately through LCR and NSFR (not in the three-pillar risk calculation)

> **Basel 3 risks: Credit + Market risk (not liquidity in the pillar framework)** -- careful with answer options (RBI 2018)

### Capital Adequacy Ratio (CAR / CRAR)
**CAR = (Tier 1 Capital + Tier 2 Capital) / Risk-Weighted Assets x 100**

| Standard | Minimum CAR | Minimum Tier 1 |
|----------|-------------|-----------------|
| Basel III (global) | 8% | 6% |
| RBI (India) | **9%** | 7% |

> **Basel = 8%, RBI = 9%** -- for RWA of 560 million: Basel capital = 44.8M, RBI capital = 50.4M (tested RBI 2017)

### Tier 1 vs Tier 2 Capital
| Tier | Components | Quality |
|------|-----------|---------|
| **Tier 1 (Core)** | Common Equity (CET1) + Additional Tier 1 | Highest quality; absorbs losses while going concern |
| **Tier 2 (Supplementary)** | Subordinated debt, general provisions, revaluation reserves | Lower quality; absorbs losses in liquidation |

> **Tier 2 = 2% of RWA** (tested SEBI 2018) -- note: CET1 = 4.5%, AT1 = 1.5%, Tier 2 = 2% under Basel III

### Basel III Capital Structure
| Component | Minimum (Basel III) |
|-----------|---------------------|
| Common Equity Tier 1 (CET1) | 4.5% of RWA |
| Additional Tier 1 (AT1) | 1.5% of RWA |
| **Total Tier 1** | **6% of RWA** |
| Tier 2 | 2% of RWA |
| **Total CAR** | **8% of RWA** |
| Capital Conservation Buffer (CCB) | 2.5% (CET1) |
| Countercyclical Buffer | 0-2.5% |

### Liquidity Requirements (Basel III)
| Requirement | Purpose |
|-------------|---------|
| **LCR** (Liquidity Coverage Ratio) | Enough high-quality liquid assets for 30-day stress |
| **NSFR** (Net Stable Funding Ratio) | Stable funding for 1-year horizon |

### Risk Mitigation Techniques
1. **Hedging**: Using derivatives to offset risk
2. **Diversification**: Spreading across assets/sectors
3. **Insurance**: Transfer risk to insurer
4. **Collateral**: Security against credit risk
5. **Netting**: Offsetting positive and negative exposures

### Who Represents India in Basel Committee?
- **RBI Governor** (not Finance Minister or Chairman)

> **RBI Governor represents India in Basel Committee** (tested SEBI 2018)

### Operational Risk
- Basel II introduced operational risk
- Defined as: Risk of loss from **inadequate or failed internal processes**, people, and systems

> **Operational risk = inadequate internal control process** (tested RBI 2018)

## PYQ Patterns
- **Total PYQs: ~8** (RBI: 5, SEBI: 3)
- **Beta measures systematic risk** (RBI 2017)
- **CAR calculation**: Basel 8% vs RBI 9% (RBI 2017)
- **Basel 3 risks: Market + Credit** (RBI 2018)
- **Three pillars of Basel 3** (RBI 2018)
- **Operational risk = failed internal processes** (RBI 2018)
- **Credit risk safety: Mortgage, Collateral, Insurance (NOT interest rate swap)** (SEBI 2018)
- **India represented by RBI Governor in Basel** (SEBI 2018)
- **Tier 2 = 2% of RWA** (SEBI 2018)

## Active Recall
1. What are the three pillars of Basel III and what does each cover?
2. What is the minimum CAR under Basel III vs RBI norms?
3. How is Beta coefficient used to measure risk?
4. What is the difference between Tier 1 and Tier 2 capital?
5. If a bank has Risk-Weighted Assets of Rs 560 million, what minimum capital is needed under RBI norms?

## Related Concepts
- [[Bonds]] -- Bond risks (credit, interest rate, reinvestment, call)
- [[Derivatives-Futures-Forwards-Swaps]] -- Derivatives as hedging/risk management tools
- [[Derivatives-Options]] -- Options Greeks measure different risk dimensions
- [[Banking-System]] -- Basel norms applied to banking regulation

## Exam Relevance

| Exam | Frequency | Phase | Depth |
|------|-----------|-------|-------|
| RBI Grade B | Very High (5 Qs) | Phase 2 | Basel III, CAR calculation, risk types |
| SEBI Grade A | Medium (3 Qs) | Phase 1 | Basel capital, risk identification |
| PFRDA | Not asked | - | Low priority |
| NABARD | Medium | Phase 2 | Credit risk in agricultural lending |
