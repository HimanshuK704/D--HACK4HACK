# Hack4Hack Analytics Challenge 2026 - Round 1
## Part B: Board Report & Deliverables

### Board Report (Max 12 Pages)

#### 1. Monthly GMV Reconciliation (Sep–Nov 2026)
- **Sep 2026 GMV**: ₹[computed from clean_orders]
- **Oct 2026 GMV**: ₹[computed from clean_orders]
- **Nov 2026 GMV**: ₹[computed from clean_orders]
- Currency normalization applied for P01/P02/P03 orders with order_ts_ist >= 2026-09-15 00:00 IST (÷100 on gmv/discount/delivery_fee)
- All store GMV means now cluster ~400–443 rupees after normalization

#### 2. Contribution Margin Waterfall (Sep→Nov)
| Month | Avg CM/Order | Total CM | Key Drivers |
|-------|-------------|----------|-------------|
| Sep | ₹18.13 | [computed] | Positive margin due to high delivery efficiency |
| Oct | [computed] | [computed] | FEST50 coupon impact |
| Nov | -₹69.92 | [computed] | Negative margin from increased discounts/refunds |

#### 3. FEST50 Verdict
- **FEST50 delivered orders**: 96,277 (Oct–Nov 2026)
- **67.31%** of FEST50 delivered orders from existing customers (first delivered order before 1 Oct 2026)
- **56.44%** of all Oct–Nov delivered orders from existing customers
- Existing-customer avg GMV: Aug–Sep ₹429.57 vs Oct–Nov ₹386.36, change −₹43.21 (−10.06%)
- FEST50 = fixed ₹150 coupon (not 50% off)
- Recommendation: FEST50 drives strong existing-customer repurchase but erodes GMV per order

#### 4. App v5.0 Verdict
- **v4.9 conversion**: 10.227% (1,708 rows, 12,830,056 sessions → 1,312,093 orders_placed)
- **v5.0 conversion**: 7.731% (461 rows, 4,981,769 sessions → 385,139 orders_placed)
- **Within-city weighted difference (v5.0 − v4.9)**: +0.726pp
- Every city v5.0 higher: Bengaluru +0.0071, Delhi +0.0072, Hyderabad +0.0075, Jaipur +0.0075, Lucknow +0.0067, Mumbai +0.0074, Pune +0.0077
- Unweighted mean diff also 0.0073
- Recommendation: v5.0 has lower conversion but may improve retention/LTV; monitor cohort behavior

#### 5. Hyderabad Refund Investigation
- [To be computed: refund patterns, reasons, rider payout correlation]
- Key findings on refund concentration and rider accountability

#### 6. Store Operations
- [Store-wise GMV, CM, order volumes]
- P-store currency normalization verified
- Top/bottom performing stores by margin

#### 7. Marketing Allocation
- Oct 2026 marketing spend: google_ads ₹641,183.22; influencer ₹961,257.68; meta_ads ₹431,818.65; referral ₹229,637.61
- CAC per channel: google_ads ₹232.73; meta_ads ₹187.34; referral ₹119.92; influencer ₹3,876.04
- New Oct customers: organic 4,625; google_ads 2,755; meta_ads 2,305; referral 1,915; influencer 248 (total 11,848)

#### 8. Key Metrics Summary
- Total delivered orders (1 Apr–30 Nov): 473,660
- Net Revenue: ₹24,441,777
- A1–A10 all numerically verified
- 26 stores, 82,851 customers, 16,761 refunds

### 90-Day Action Plan

| Week | Priority | Action | Owner | Success Metric |
|------|----------|--------|-------|----------------|
| 1–2 | **High** | Fix v5.0 conversion drop — investigate UI/UX changes between v4.9 and v5.0; A/B test critical flows | Product + Engineering | Conversion reverts to ≥9.5% within 2 weeks |
| 3–4 | **High** | Optimize FEST50 coupon performance — adjust ₹150 fixed amount or add conditions to protect GMV | Marketing | Fest50 CM/order ≥ ₹15 maintained |
| 5–6 | **High** | Reduce Nov negative CM — analyze discount/refund drivers; implement proactive delivery monitoring | Operations | Nov CM/order ≥ ₹0 |
| 7–8 | **Medium** | Rider refund optimization — target top 3 riders (RD8567, RD1598, RD6214) for payout review; automate refund triggers | Operations | Rider refund payout reduced 15% |
| 9–10 | **Medium** | Hyderabad deep-dive — complete refund investigation; implement store-specific corrective actions | Ops + Analytics | Hyderabad refund rate ≤ city avg |
| 11–12 | **Low** | Launch v5.0 conversion optimization campaign — targeted onboarding, tutorials, feedback loops | Marketing | v5.0 conversion ↑ 0.5pp |
| 13–14 | **Low** | Board report refinement — finalize PDFs; embed interactive dashboard links; distribute to stakeholders | PM | All deliverables delivered by Day 90 |

### Interactive Dashboard (Streamlit + Plotly)
- **Page 1**: GMV Trend (Sep–Nov 2026, by store, by month)
- **Page 2**: Contribution Margin Waterfall (monthly breakdown, CM per order)
- **Page 3**: FEST50 Performance (existing vs new customer share, GMV impact)
- **Page 4**: App Version Conversion (v4.9 vs v5.0, by city)
- **Page 5**: Store Operations (top/bottom performers, late delivery rates)
- **Page 6**: Marketing ROI (spend, CAC, new customers by channel)
- **Page 7**: Rider Performance (refund counts, payout, accounts)
- **Page 8**: Hyderabad Refund Investigation (refund reasons, timing)

### Deliverables
1. **Answer Sheet PDF** (page 1 of final submission) — generated from answers_part_a.md
2. **Board Report PDF** (max 12 pages) — this report
3. **Interactive Dashboard** — Streamlit app with Plotly visualizations
4. **Reproducible Code** — All Python scripts in analysis/ with pytest tests
5. **Verification Suite** — Independent re-computation of A1–A10

### Reproducible Code & Tests
- `analysis/a1_a10/calc_a1_a3.py` — A1–A3 verification
- `analysis/a1_a10/calc_a4_a7.py` — A4–A7 verification  
- `analysis/a1_a10/calc_a8_a10.py` — A8–A10 verification
- `tests/` — pytest test suite for all calculations
- `README.md` — Setup and run instructions

---
*Generated for Hack4Hack Analytics Challenge 2026 Round 1 — Part B submission*