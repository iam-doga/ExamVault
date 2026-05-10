---
subject: Finance
topic: Bonds
subtopics:
  - Bond Features & Characteristics
  - Types of Bonds (13+ types)
  - Yield vs Interest
  - Yield to Maturity (YTM)
  - Bond Pricing (Regular, Zero-Coupon, Perpetual)
  - Price-Yield-Interest Rate Relationships
  - Malkiel Properties
  - Yield to Call (YTC)
  - Holding Period Return (HPR)
  - Bond Risks
  - Green/Sovereign Bonds
exams: [SEBI, RBI, NABARD, IRDAI]
pyq_count: 10
priority: critical
last_reviewed: null
source: merged

irdai_probability: medium
sebi_probability: high
answer_practiced: false
---
# Bonds

## Quick Summary
Bonds are debt instruments where the issuer borrows from investors, pays periodic coupon interest, and returns the face value at maturity. This is the highest-frequency PYQ topic in Finance. The three key relationships (price-interest rate, price-yield, interest rate-yield) are tested repeatedly. Bond pricing, YTM calculation, and bond type identification are exam staples.

## Core Concepts

### Bond Basics
- **Face Value (Par Value)**: Amount repaid at maturity (typically Rs 1000)
- **Coupon Rate**: Fixed % of face value paid as interest; always calculated on face value
- **Maturity**: Date when principal is returned
- **Current Market Price (CMP)**: Price the bond trades at in secondary market
- **Premium**: CMP > Face Value; **Discount**: CMP < Face Value; **At Par**: CMP = Face Value

### The Three Critical Relationships
| Relationship | Direction | Explanation |
|-------------|-----------|-------------|
| Bond Price vs Interest Rate | **Inverse** | Rates up -> existing bonds less attractive -> price falls |
| Interest Rate vs Yield | **Positive** | Rates up -> new bonds offer higher yield |
| Bond Price vs Yield | **Inverse** | Price up -> yield = coupon/price falls |

> This is the single most tested concept in bond PYQs.

### Types of Bonds (Exam-Critical List)
| Type | Key Feature |
|------|------------|
| Government Bonds | Highest safety; Bills (<1yr), Notes (1-10yr), Bonds (>10yr) |
| Corporate Bonds | Riskier; depends on issuer credit rating |
| Zero-Coupon Bonds | No coupon; issued at deep discount; Price = M/(1+i)^n |
| Perpetual Bonds (Consols) | No maturity; pays coupon forever; Price = C/r |
| Callable Bonds | Issuer can redeem before maturity (call risk) |
| Puttable Bonds | Investor can sell back to issuer before maturity |
| Convertible Bonds | Can convert to equity shares |
| Serial Bonds | Multiple maturity dates; redeemed in installments |
| Floating Rate Bonds | Coupon linked to benchmark (e.g., Repo Rate + spread) |
| Inverse Floaters | Coupon = Fixed Rate - Benchmark (moves opposite) |
| Junk Bonds | High default risk; high yield |
| Green Bonds | Finance environmental projects; Blue=water, Yellow=solar |
| Sovereign Green Bonds | Issued by RBI for reducing carbon intensity |

### Bond Pricing Formulas

**Regular Bond Price:**
Price = C x [1 - (1+i)^(-n)] / i + M / (1+i)^n
(PV of coupon annuity + PV of face value)

**Zero-Coupon Bond:**
Price = M / (1+i)^n

**Perpetual Bond:**
Price = C / r

### Yield to Maturity (YTM)
YTM = [C + (M - P)/n] / [(M + P)/2]
- Assumes: (1) hold till maturity, (2) reinvest coupons at YTM rate
- **Both assumptions are tested in PYQs**

### Yield to Call (YTC)
YTC = [C + (Call Price - P)/n] / [(Call Price + P)/2]
- Used when bond is callable; maturity replaced by call date

### Holding Period Return (HPR)
HPR = [Income + (End Value - Initial Value)] / Initial Value
Annualized HPR = [(1 + HPR)]^(1/t) - 1

### Malkiel's Five Properties
1. **Inverse relationship** between bond prices and market interest rates
2. Relationship is **convex**, not linear
3. **Longer maturity** = greater price sensitivity to rate changes
4. **Convexity increases** with maturity
5. **Higher coupon** bonds are less sensitive to rate changes than lower coupon bonds

### Bond Risks
| Risk | Description |
|------|-------------|
| Credit/Default Risk | Issuer fails to pay |
| Interest Rate Risk | Price falls when rates rise |
| Reinvestment Risk | Coupons reinvested at lower rates |
| Liquidity Risk | Hard to sell at fair price |
| Call Risk | Issuer redeems early when rates fall |

### Other Concepts
- **Sinking Fund**: Annual contributions to repay bond principal at maturity
- **Amortizing Bonds**: Principal repaid over life (home loans, auto loans)
- **Mortgage Bonds**: Real property pledged as collateral
- **Equipment Trust Bonds**: Machinery/equipment as collateral
- **Balloon Repayment**: Interest during life, full principal at end
- **Credit Rating Agencies in India**: CRISIL, ICRA, CARE, India Ratings, Brickwork

## PYQ Patterns
- **Total PYQs: 10** (RBI: 7, SEBI: 3, PFRDA: 0)
- **Most tested sub-topics**: Zero-coupon bond identification & pricing, YTM assumptions, bond price-yield relationship, consol/perpetual bonds, serial bonds
- **Calculation Qs**: Zero-coupon pricing (M/(1+i)^n), YTM formula
- **Conceptual traps**: "When price increases, yield increases" is FALSE (tested in SEBI 2018)
- Statement D about zero-coupon bonds: price change does NOT affect yield (tricky)
- **SEBI specifically tests**: YTM definition, price-yield relationship, call risk

## Active Recall
1. What are the two assumptions underlying YTM?
2. A zero-coupon bond with par Rs 1000, 3 years, 8% yield -- what is the price?
3. What is a consol bond and what is its pricing formula?
4. Which Malkiel property explains why 10-year bonds fluctuate more than 3-year bonds?
5. If interest rates fall, what happens to bond prices and why do issuers call bonds?

## Related Concepts
- [[Time-Value-of-Money]] -- PV/FV formulas are the building blocks
- [[Debt-and-Money-Market]] -- Government securities, T-bills, money market instruments
- [[RBI-Functions]] -- RBI's role in G-sec market, NDS-OM, Retail Direct
- [[Derivatives-Futures-Forwards-Swaps]] -- Interest rate swaps on bonds

## Exam Relevance

| Exam | Frequency | Phase | Depth |
|------|-----------|-------|-------|
| RBI Grade B | Very High (7 Qs) | Phase 2 | Numerical + conceptual |
| SEBI Grade A | High (3 Qs) | Phase 1 | Conceptual relationships |
| PFRDA | Not asked yet | - | May appear |
| NABARD | Low-Medium | Phase 2 | Basic bond types |
