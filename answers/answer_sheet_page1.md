# Hack4Hack Analytics Challenge 2026 - Round 1
## Part A: Answer Sheet

| # | Answer | Value |
|---|--------|-------|
| **A1** | Total delivered orders (1 Apr – 30 Nov 2026 IST) | **473,660** |
| **A2** | Net Revenue | **₹24,441,777** |
| **A3** | Sep avg CM/order | **₹18.13** |
| | Nov avg CM/order | **-₹69.92** |
| **A4** | Cohort size (July 2026) | **7,297** |
| | Repeat rate within 720h | **71.5%** |
| **A5** | Late repeat rate | **67.42%** |
| | Ontime repeat rate | **85.11%** |
| **A6** | B03 Nov late share | **68.57%** (2,997 delivered, 2,055 late) |
| | Peak week (2026-11-10) | **71.57%** (721 orders, 516 late) |
| **A7** | RD8567 | 48 refunds, ₹30,327.04, 38 accounts |
| | RD1598 | 35 refunds, ₹23,432.88, 30 accounts |
| | RD6214 | 34 refunds, ₹23,896.28, 31 accounts |
| **A8** | v4.9 conversion | **10.227%** |
| | v5.0 conversion | **7.731%** |
| | Within-city weighted diff (v5.0−v4.9) | **+0.726pp** |
| **A9** | FEST50 existing-customer share | **67.31%** |
| | Aug–Sep existing GMV vs Oct–Nov | ₹429.57 vs ₹386.36, change −₹43.21 (−10.06%) |
| **A10** | CAC: google_ads | **₹232.73** |
| | CAC: meta_ads | **₹187.34** |
| | CAC: referral | **₹119.92** |
| | CAC: influencer | **₹3,876.04** |

---
**Verification**: All values re-computed from clean_orders.parquet, clean_customers.parquet, clean_refunds.parquet, sessions.parquet, and marketing.parquet in data/processed/.

**Key assumptions & rules applied**:
- UTC→IST conversion (UTC+5:30), weeks Monday-start
- Exact duplicate rows removed; customer IDs starting with "QA" excluded; store S000 excluded
- Amounts in INR; clean delivered orders only
- Currency normalization: P01/P02/P03 orders with order_ts_ist >= 2026-09-15 00:00 IST: gmv/discount/delivery_fee ÷100
- Contribution Margin: (GMV − Discount + Delivery Fee) − COGS (76% × GMV) − Rider Payout (₹32 + ₹1.50 × delivered_minutes) − Packaging (₹6) − Payment Gateway (1.8% × Net Revenue for UPI/card, ₹0 for COD) − Refunds (from refunds.csv, counted in order's month)
- Late delivery: delivered_minutes > promised_minutes + 5
- Refunds counted in the order's month, not the refund transaction month
- Cancelled orders excluded from Contribution Margin
- Coupons: FEST50 = fixed ₹150 (NOT 50% off); WELCOME100 = capped ₹100; SAVE30 = fixed ₹30
- A10 CAC = total marketing spend per channel ÷ new customers acquired in Oct 2026 per channel
- A9 %: 67.31% refers to FEST50 delivered orders from existing customers; 56.44% refers to all Oct–Nov delivered orders from existing customers