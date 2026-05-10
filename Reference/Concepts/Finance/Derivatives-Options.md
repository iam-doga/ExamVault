---
subject: Finance
topic: Derivatives - Options
subtopics:
  - Call & Put Options
  - Rights vs Obligations
  - Premium
  - Payoff Graphs (Call/Put Buyer & Seller)
  - ITM, ATM, OTM
  - American vs European Options
  - Option Greeks (Delta, Gamma, Theta, Vega, Rho)
  - Black-Scholes Model
  - Factors Affecting Option Pricing
exams: [SEBI, RBI, NABARD, IRDAI]
pyq_count: 6
priority: critical
last_reviewed: null
source: merged

irdai_probability: low
sebi_probability: near-certain
answer_practiced: false
---
# Derivatives - Options

## Quick Summary
Options give the buyer the right (not obligation) to buy/sell at a predetermined strike price. The buyer pays a premium for this right; the seller is obligated. Your trading experience makes this a scoring topic -- the exam tests Greeks, ITM/OTM classification, and profit calculations. SEBI asks more numerical Qs here than RBI.

## Core Concepts

### Call Option
- **Buyer (Holder)**: Right to BUY at strike price; pays premium
- **Seller (Writer)**: Obligation to SELL if buyer exercises; receives premium
- Exercise when: CMP > Strike Price (profitable for buyer)

### Put Option
- **Buyer (Holder)**: Right to SELL at strike price; pays premium
- **Seller (Writer)**: Obligation to BUY if buyer exercises; receives premium
- Exercise when: CMP < Strike Price (profitable for buyer)

### The Core Table (Exam Must-Know)

| | Call | Put |
|---|------|-----|
| **Buyer** | Right to buy | Right to sell |
| **Seller** | Obligation to sell | Obligation to buy |
| **Buyer profits when** | CMP > Strike + Premium | CMP < Strike - Premium |
| **Max loss for buyer** | Premium paid | Premium paid |
| **Max loss for seller** | Unlimited (call) | Strike - Premium (put) |

### Profit Calculations
**Call Buyer Profit** = CMP - Strike Price - Total Premium
**Put Buyer Profit** = Strike Price - CMP - Total Premium
If in loss, buyer simply does not exercise -> max loss = premium

### Moneyness of Options
| Status | Call Option | Put Option |
|--------|------------|------------|
| **In the Money (ITM)** | CMP > Strike | CMP < Strike |
| **At the Money (ATM)** | CMP = Strike | CMP = Strike |
| **Out of the Money (OTM)** | CMP < Strike | CMP > Strike |

> SEBI 2022 asked: "Strike > CMP under call option = ?" Answer: OTM

### American vs European Options
| Type | Exercise |
|------|----------|
| American | Any time before or on expiry |
| European | Only on expiry date |
- In India, stock options are European; index options are also European

### Option Greeks
| Greek | Measures | Exam Relevance |
|-------|----------|----------------|
| **Delta** | Rate of change of option price w.r.t. underlying price | High |
| **Gamma** | Rate of change of Delta | Medium |
| **Theta** | Rate of decline due to time passage (time decay) | Tested in PFRDA 2022 |
| **Vega** | Sensitivity to volatility changes | Medium |
| **Rho** | Sensitivity to interest rate changes | Low |

### Factors Affecting Option Pricing
1. Current price of underlying
2. Strike price
3. Time to expiry (longer = more valuable)
4. Volatility (higher = more valuable)
5. Risk-free interest rate
6. Dividends (for stock options)

### Black-Scholes Model
- Pricing model for European options
- Inputs: stock price, strike price, time, volatility, risk-free rate
- Assumes: continuous compounding, no dividends, efficient markets

### Key Terms
- **Open Interest**: Total number of outstanding (unsettled) contracts
- **Lot Size**: Standardized number of shares per contract (Nifty = 75 per lot)
- **Premium**: Price paid by buyer to seller for the option right

## PYQ Patterns
- **Total PYQs: 6** (RBI: 1, SEBI: 3, PFRDA: 2)
- **RBI 2019**: Put buyer has right to sell before maturity
- **SEBI 2020**: Open Interest = contracts outstanding; Nifty option profit calculation (75 shares x 10 lots x (80-50) premium gain - 225 expenses = 22,275)
- **SEBI 2022**: Strike > CMP in call = OTM
- **PFRDA 2022**: Theta measures time decay
- **Calculation trap**: Remember to account for total premium (annual x years) and transaction costs

## Active Recall
1. What is the maximum loss for an option buyer? Why?
2. For a call option, when is it "in the money"?
3. Which Greek measures the impact of time decay on option value?
4. A person buys 10 lots of Nifty call at Rs 50 premium, exits at Rs 80, expenses Rs 225. What is net profit? (Lot = 75 shares)
5. Why does a put buyer profit when CMP falls below strike price?

## Related Concepts
- [[Derivatives-Futures-Forwards-Swaps]] -- Futures have obligations on both sides; options have right for buyer
- [[Risk-Management]] -- Options as hedging instruments, protective puts
- [[Equity-Markets]] -- Stock options linked to equity trading
- [[Time-Value-of-Money]] -- Black-Scholes uses continuous compounding

## Exam Relevance

| Exam | Frequency | Phase | Depth |
|------|-----------|-------|-------|
| RBI Grade B | Low (1 Q) | Phase 2 | Conceptual |
| SEBI Grade A | High (3 Qs) | Phase 1 & 2 | Numerical + conceptual |
| PFRDA | Medium (2 Qs) | Phase 2 | Greeks, definitions |
| NABARD | Low | - | Basic awareness |
