---
subject: Finance
topic: Derivatives - Futures, Forwards & Swaps
subtopics:
  - Derivative Definition & Features
  - Underlying Assets (4 types)
  - Forward Contracts
  - Futures Contracts
  - Futures vs Forwards
  - Payoff Graphs (Long/Short)
  - Margins (Initial, Maintenance, Margin Call)
  - Futures Pricing (Cost of Carry)
  - Hedging, Speculation, Arbitrage
  - Swaps (Interest Rate, Currency, Commodity)
exams: [SEBI, RBI, NABARD, IRDAI]
pyq_count: 12
priority: critical
last_reviewed: null
source: merged

irdai_probability: low
sebi_probability: near-certain
answer_practiced: false
---
# Derivatives - Futures, Forwards & Swaps

## Quick Summary
Derivatives derive value from an underlying asset. Forwards are private OTC contracts; futures are standardized exchange-traded versions. Swaps exchange cash flow streams. This topic tests heavily across RBI, SEBI, and PFRDA. Your trading background makes this a quick-score chapter -- focus on the exam-specific traps (OTC vs exchange, margin calculations, which risk derivatives eliminate).

## Core Concepts

### What is a Derivative?
A financial contract between two parties to lock in the price of an underlying asset today, with execution in the future. The derivative derives its value from the underlying.

### Key Features
1. **Two parties** -- buyer and seller
2. **Zero-sum game** -- one party's gain = other's loss
3. **Risk management tool** -- primary purpose is hedging
4. **Tradeable** -- certain derivatives trade on exchanges
5. **Value = f(underlying)** -- directly proportional to underlying asset price

### Four Types of Underlying Assets
Shares | Commodities | Currencies | Interest Rates

### Forwards
| Feature | Detail |
|---------|--------|
| Traded on | OTC (Over the Counter) -- private agreement |
| Standardization | Non-standardized, customizable |
| Counterparty risk | High (no exchange guarantee) |
| Liquidity | Low |
| Settlement | Usually physical delivery |
| Regulation | Minimal |

### Futures
| Feature | Detail |
|---------|--------|
| Traded on | Exchange (NSE, BSE, MCX) |
| Standardization | Fully standardized (lot size, expiry) |
| Counterparty risk | Low (clearing house guarantee) |
| Liquidity | High |
| Settlement | Cash or physical |
| Regulation | SEBI regulated |

### Futures vs Forwards (Exam Favorite)
| Basis | Forwards | Futures |
|-------|----------|---------|
| Trading venue | OTC | Exchange |
| Customization | Fully customizable | Standardized |
| Counterparty risk | High | Low (clearing house) |
| Liquidity | Low | High |
| Mark-to-market | No daily settlement | Daily MTM |
| Regulation | Unregulated | SEBI regulated |

### Three Market Participants
| Participant | Purpose | Risk Attitude |
|-------------|---------|---------------|
| **Hedger** | Reduce/eliminate price risk | Risk-averse |
| **Speculator** | Profit from price movement | Risk-taker |
| **Arbitrageur** | Risk-free profit from mispricing | Risk-neutral |

### Payoff in Futures
- **Long (Buyer)**: Profit = Spot Price at Expiry - Locked Price
- **Short (Seller)**: Profit = Locked Price - Spot Price at Expiry
- If CMP > Locked Price: Buyer profits, Seller loses
- If CMP < Locked Price: Seller profits, Buyer loses

### Margins in Futures
| Margin Type | Description |
|-------------|-------------|
| Initial Margin | Upfront deposit (% of contract value) |
| Maintenance Margin | Minimum balance to maintain |
| Margin Call | Triggered when balance falls below maintenance margin |
| Variation Margin | Additional funds deposited after margin call |

**Leverage effect**: With 20% margin, a 10% price move = 50% return on margin

### Futures Pricing
**Cost of Carry Model**: F = S x e^(r x t)
or simplified: F = S x (1 + r)^t
Where F = futures price, S = spot price, r = risk-free rate, t = time to expiry

### Swaps
Exchange of cash flow streams between two parties.

| Type | What is Exchanged |
|------|-------------------|
| Interest Rate Swap | Fixed rate <-> Floating rate payments |
| Currency Swap | Cash flows in different currencies |
| Commodity Swap | Fixed price <-> Market price of commodity |

- Swaps are **OTC instruments** (like forwards)
- Used for hedging interest rate and currency exposure

### Key Terms
- **Spot Price**: Current market price on contract signing date
- **Locked/Strike Price**: Agreed price in the derivative contract
- **Contract Size**: Quantity of underlying per contract
- **Contract Value**: Locked Price x Contract Size
- **Settlement Date**: Date of actual delivery/cash settlement
- **Maturity/Expiry**: End date of the derivative contract

## PYQ Patterns
- **Total PYQs: ~12** (RBI: 6, SEBI: ~4, PFRDA: 2)
- **Most tested**: Derivatives derive value from underlying (asked 2x), forwards/swaps are OTC, hedging transfers price risk, margin calculation with leverage
- **Calculation Q**: Spot buy at 400 sell at 440 = 10% return; Futures with 20% margin buy 400 sell 440 = 50% return (tested RBI 2017)
- **Trap**: "Which risk can derivatives eliminate?" -- answer is Market/Price risk (not systemic)
- **SEBI tests**: Standardized forward = futures; private agreement = forward
- **PFRDA tests**: "Playing safe/reducing loss" = hedging; "Not a derivative" = debentures

## Active Recall
1. What is the fundamental difference between a forward and a futures contract?
2. If you buy futures at 400 with 20% margin and sell at 440, what is your profit percentage?
3. Name the three participants in the derivatives market and their objectives.
4. Why are forwards and swaps said to have higher counterparty risk than futures?
5. In a currency swap, what exactly is being exchanged between the two parties?

## Related Concepts
- [[Derivatives-Options]] -- Options add the right-not-obligation dimension
- [[Forex-Market]] -- Currency forwards and swaps are critical in forex hedging
- [[Bonds]] -- Interest rate swaps are used to manage bond portfolio risk
- [[Risk-Management]] -- Derivatives as risk management tools

## Exam Relevance

| Exam | Frequency | Phase | Depth |
|------|-----------|-------|-------|
| RBI Grade B | Very High (6 Qs) | Phase 2 | Conceptual + numerical |
| SEBI Grade A | High (4 Qs) | Phase 1 & 2 | Definitions, identification |
| PFRDA | Medium (2 Qs) | Phase 1 & 2 | Conceptual |
| NABARD | Low | Phase 2 | Basic awareness |
