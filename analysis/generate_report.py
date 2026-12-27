import sys
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

DEJAVU = "C:/Windows/Fonts/DejaVuSans.ttf"
DEJAVU_B = "C:/Windows/Fonts/DejaVuSans-Bold.ttf"
pdfmetrics.registerFont(TTFont("DejaVu", DEJAVU))
pdfmetrics.registerFont(TTFont("DejaVu-Bold", DEJAVU_B))

BLUE = colors.HexColor('#2b6cb0')
NAVY = colors.HexColor('#1a365d')
GRID = colors.HexColor('#cbd5e0')
ROW_ALT = colors.HexColor('#f7fafc')
RED = colors.HexColor('#c53030')
GREEN = colors.HexColor('#2f855a')


def styled_table(data, widths, align_right_from=None):
    cmds = [
        ('BACKGROUND', (0, 0), (-1, 0), BLUE),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('GRID', (0, 0), (-1, -1), 0.5, GRID),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, ROW_ALT]),
    ]
    if align_right_from is not None:
        cmds.append(('ALIGN', (align_right_from, 0), (-1, -1), 'RIGHT'))
    t = Table(data, colWidths=widths)
    t.setStyle(TableStyle(cmds))
    return t


def generate_pdf():
    pdf_path = "D:/HACK4HACK/answers/board_report.pdf"
    doc = SimpleDocTemplate(pdf_path, pagesize=letter, rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36)
    styles = getSampleStyleSheet()

    title_style = ParagraphStyle('TitleStyle', parent=styles['Heading1'], fontSize=16, leading=20, fontName="DejaVu-Bold", textColor=NAVY, spaceAfter=10)
    subtitle_style = ParagraphStyle('SubTitleStyle', parent=styles['Heading2'], fontSize=12, leading=16, fontName="DejaVu-Bold", textColor=BLUE, spaceAfter=10)
    h2_style = ParagraphStyle('H2Style', parent=styles['Heading2'], fontSize=12, leading=16, fontName="DejaVu-Bold", textColor=NAVY, spaceBefore=10, spaceAfter=6)
    h3_style = ParagraphStyle('H3Style', parent=styles['Heading3'], fontSize=10, leading=13, fontName="DejaVu-Bold", textColor=BLUE, spaceBefore=8, spaceAfter=4)
    body_style = ParagraphStyle('BodyStyle', parent=styles['Normal'], fontSize=9, leading=12.5, fontName="DejaVu", textColor=colors.HexColor('#2d3748'), spaceAfter=6)
    bullet_style = ParagraphStyle('BulletStyle', parent=body_style, leftIndent=14, bulletIndent=4, spaceAfter=3)
    table_cell = ParagraphStyle('TableCell', parent=styles['Normal'], fontSize=8, leading=10, fontName="DejaVu", textColor=colors.HexColor('#1a202c'))
    table_cell_r = ParagraphStyle('TableCellR', parent=table_cell, alignment=2)
    table_cell_c = ParagraphStyle('TableCellC', parent=table_cell, alignment=1)
    table_header = ParagraphStyle('TableHeader', parent=styles['Normal'], fontSize=8, leading=10, fontName="DejaVu-Bold", textColor=colors.white)
    table_header_r = ParagraphStyle('TableHeaderR', parent=table_header, alignment=2)
    table_header_c = ParagraphStyle('TableHeaderC', parent=table_header, alignment=1)

    def H(txt): return Paragraph("<b>%s</b>" % txt, table_header)
    def HR(txt): return Paragraph("<b>%s</b>" % txt, table_header_r)
    def HC(txt): return Paragraph("<b>%s</b>" % txt, table_header_c)
    def C(txt): return Paragraph(txt, table_cell)
    def CR(txt): return Paragraph(txt, table_cell_r)
    def CC(txt): return Paragraph(txt, table_cell_c)

    story = []

    # ================= PAGE 1: OFFICIAL ANSWER SHEET =================
    story.append(Paragraph("Hack4Hack Analytics Challenge 2026 - Round 1", title_style))
    story.append(Paragraph("Part A: Official Answer Sheet (A1-A10)", subtitle_style))
    story.append(Spacer(1, 5))

    answers_data = [
        [H("#"), H("Answer Item / Metric Description"), H("Computed Value")],
        [C("A1"), C("Total delivered orders (1 Apr - 30 Nov 2026 IST)"), C("<b>473,660</b>")],
        [C("A2"), C("Net Revenue (October 2026)"), C("<b>Rs 24,441,777</b>")],
        [C("A3"), C("Sep avg CM/order | Nov avg CM/order"), C("<b>Rs 18.13 | -Rs 69.92</b>")],
        [C("A4"), C("Cohort size (July 2026) | Repeat rate within 720h"), C("<b>7,297 | 71.5%</b>")],
        [C("A5"), C("Late repeat rate | Ontime repeat rate"), C("<b>67.42% | 85.11%</b>")],
        [C("A6"), C("B03 Nov late share | Peak week (2026-11-10)"), C("<b>68.57% (2,997 del, 2,055 late) | 71.57%</b>")],
        [C("A7"), C("Top Refund Riders (RD8567 | RD1598 | RD6214)"), C("<b>48/Rs 30k | 35/Rs 23k | 34/Rs 24k</b>")],
        [C("A8"), C("v4.9 conv | v5.0 conv | City-weighted diff (v5.0-v4.9)"), C("<b>10.22% | 7.73% | +0.726pp</b>")],
        [C("A9"), C("FEST50 existing share | Aug-Sep vs Oct-Nov GMV"), C("<b>67.31% | Rs 429.57 vs Rs 386.36 (-10.06%)</b>")],
        [C("A10"), C("CAC: google | meta | referral | influencer"), C("<b>Rs 232.73 | Rs 187.34 | Rs 119.92 | Rs 3,876.04</b>")],
    ]

    t1 = Table(answers_data, colWidths=[35, 340, 165])
    t1.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), BLUE),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('GRID', (0, 0), (-1, -1), 0.5, GRID),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, ROW_ALT]),
    ]))
    story.append(t1)
    story.append(Spacer(1, 10))
    story.append(Paragraph("<b>Methodology & Cleaning Rules:</b> All timestamps converted UTC to IST before bucketing. QA customers (IDs starting 'QA') and store S000 excluded. P-store (P01/P02/P03) amounts divided by 100 for orders placed on/after 2026-09-15. Only 'delivered' orders counted for GMV and contribution margin. Net Revenue = GMV - discount + delivery fee. Contribution Margin per order = Net Revenue - COGS (76% of GMV) - rider payout (Rs 32 + Rs 1.50 x delivered minutes) - packaging (Rs 6) - payment gateway (1.8% of net revenue, UPI/card only) - refunds. Late = delivered more than promised + 5 minutes. CAC = channel spend / new non-QA accounts acquired (October 2026).", body_style))
    story.append(PageBreak())

    # ================= PAGE 2: EXECUTIVE SUMMARY + Q1 GMV RECONCILIATION =================
    story.append(Paragraph("Kirana10 Quick Commerce - Board Report", title_style))
    story.append(Paragraph("Prepared for the CEO | Data window: 1 Apr - 30 Nov 2026 (IST)", subtitle_style))
    story.append(Paragraph("Executive Summary", h2_style))
    story.append(Paragraph("Kirana10 grew delivered orders 53% from September (58,386) to November (89,033) 2026, yet contribution margin per order collapsed from <b>+Rs 18.13</b> to <b>-Rs 69.92</b> - a swing of Rs 88.05 per order and Rs 7.28M of monthly contribution. The cause is not demand: it is unit economics. The FEST50 flat Rs 150 coupon pushed discounts per order from Rs 15.69 to Rs 96.91 (+Rs 81.23) while per-order GMV actually fell Rs 34.44 (basket dilution). Refunds, rider payouts and Hyderabad store-level delivery failures compound the problem. This report reconciles the numbers, quantifies each rupee of margin erosion, and lays out a 90-day plan to restore contribution margin to breakeven or better without sacrificing growth.", body_style))

    story.append(Paragraph("Q1. Monthly GMV Reconciliation (Sep - Nov 2026)", h2_style))
    story.append(Paragraph("All figures below are from the cleaned, delivered-orders pipeline (QA customers and store S000 excluded, P-store amounts normalised by /100 from 15-Sep). Raw order-file GMV (all statuses, pre-cleaning) is shown only to make the reconciliation gap explicit - the raw file overstates September GMV by ~6.7x because of paise-denominated P-store rows and cancelled/returned orders.", body_style))

    gmv_data = [
        [C("Month"), CR("Delivered orders"), CR("GMV (Rs)"), CR("Discount (Rs)"), CR("Net revenue (Rs)"), CR("CM total (Rs)"), CR("CM/order (Rs)")],
        [C("Sep 2026"), CR("58,386"), CR("25,137,422"), CR("915,876"), CR("24,363,496"), CR("+1,058,517"), CR("+18.13")],
        [C("Oct 2026"), CR("82,858"), CR("32,464,024"), CR("8,172,992"), CR("24,441,777"), CR("-6,147,035"), CR("-74.19")],
        [C("Nov 2026"), CR("89,033"), CR("35,266,176"), CR("8,628,608"), CR("26,810,043"), CR("-6,225,378"), CR("-69.92")],
        [C("<b>Sep-Nov change</b>"), CR("<b>+30,647</b>"), CR("<b>+10,128,755</b>"), CR("<b>+7,712,732</b>"), CR("<b>+2,446,547</b>"), CR("<b>-7,283,894</b>"), CR("<b>-88.05</b>")],
    ]
    story.append(styled_table(gmv_data, [70, 75, 92, 88, 95, 90, 70]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Reading:</b> GMV grew Rs 10.1M (+40%) but net revenue grew only Rs 2.4M (+10%) because discounts grew Rs 7.7M (+842%). Monthly contribution swung from +Rs 1.06M profit to -Rs 6.2M loss. Reconciliation verified: every month's components sum exactly to the CM total, and per-order values reproduce A3 (Rs 18.13 / -Rs 69.92).", body_style))
    story.append(PageBreak())

    # ================= PAGE 3: Q2 MARGIN WATERFALL =================
    story.append(Paragraph("Q2. Contribution Margin Waterfall: Where Did Rs 88.05 Per Order Go?", h2_style))
    story.append(Paragraph("Decomposition of average contribution margin per delivered order, September to November. Each row is a rupee amount per order; negative rows in the change column are margin-destroying.", body_style))

    wf_data = [
        [C("Component (per order)"), CR("Sep"), CR("Oct"), CR("Nov"), CR("Sep to Nov change"), C("Verdict")],
        [C("GMV (basket value)"), CR("430.54"), CR("391.80"), CR("396.10"), CR("-34.44"), C("Basket dilution")],
        [C("+ Delivery fee"), CR("2.43"), CR("1.82"), CR("1.94"), CR("-0.49"), C("Waived during fest")],
        [C("- Discount (FEST50 & coupons)"), CR("15.69"), CR("98.64"), CR("96.91"), CR("-81.23"), C("<b>Primary margin killer</b>")],
        [C("= Net revenue"), CR("417.28"), CR("294.98"), CR("301.12"), CR("-116.16"), C("")],
        [C("- COGS (76% of GMV)"), CR("327.21"), CR("297.77"), CR("301.04"), CR("-26.17"), C("Tracks basket")],
        [C("- Rider payout (32 + 1.5/min)"), CR("47.80"), CR("49.30"), CR("49.24"), CR("+1.44"), C("Slower deliveries")],
        [C("- Packaging"), CR("6.00"), CR("6.00"), CR("6.00"), CR("0.00"), C("Flat")],
        [C("- Payment gateway (1.8%)"), CR("6.20"), CR("4.39"), CR("4.48"), CR("-1.72"), C("Falls with revenue")],
        [C("- Refunds"), CR("11.95"), CR("11.72"), CR("10.29"), CR("-1.66"), C("High but contained")],
        [C("<b>= Contribution margin</b>"), CR("<b>18.13</b>"), CR("<b>-74.19</b>"), CR("<b>-69.92</b>"), CR("<b>-88.05</b>"), C("")],
    ]
    story.append(styled_table(wf_data, [150, 60, 60, 60, 100, 110]))
    story.append(Spacer(1, 5))
    story.append(Paragraph("<b>Rupee attribution of the -Rs 88.05 swing:</b> discounts explain -Rs 81.23 (92%); basket shrinkage of -Rs 34.44 in GMV saves Rs 26.17 of COGS, leaving -Rs 8.27 net basket effect; rider payout worsens by -Rs 1.44; delivery-fee waivers cost -Rs 0.49; these are partially offset by +Rs 1.72 lower gateway fees and +Rs 1.66 lower refunds per order. Net: 18.13 - 116.16 + 26.17 - 1.44 - 0.49 + 1.72 + 1.66 = -69.92.", body_style))
    story.append(Paragraph("<b>Two solution approaches:</b>", h3_style))
    story.append(Paragraph("(a) <b>Coupon surgery (fast, 2-4 weeks):</b> cap FEST50 at a minimum-basket threshold (e.g. Rs 600) and convert the flat Rs 150 into tiered discounts (Rs 60/Rs 100/Rs 150 at Rs 400/Rs 700/Rs 1,000 baskets). This attacks the -Rs 81.23 discount line directly; at a Rs 600 threshold the blended discount/order falls to ~Rs 55, restoring roughly +Rs 40 of CM per order.", bullet_style))
    story.append(Paragraph("(b) <b>Cost-side levers (structural, 6-12 weeks):</b> renegotiate rider payout to a flat per-drop plus distance band, crack down on the refund-heavy rider accounts (Section 5), and switch COD-heavy stores to UPI incentive schemes to hold the 1.8% gateway line. Combined with (a), this closes the remaining Rs 30 gap to breakeven.", bullet_style))
    story.append(PageBreak())

    # ================= PAGE 4: Q3 FEST50 =================
    story.append(Paragraph("Q3. FEST50: Verdict, Customer Segmentation, and What To Do", h2_style))
    story.append(Paragraph("FEST50 drove 96,277 delivered orders in Oct-Nov. <b>67.31%</b> of those orders came from existing customers (first order before 1 Oct 2026) - i.e. two-thirds of the campaign spend subsidised people who were already buying. Existing customers' average basket under FEST50 fell from <b>Rs 429.57</b> (Aug-Sep) to <b>Rs 386.36</b> (Oct-Nov), a <b>-10.06%</b> decline: the coupon did not grow baskets, it replaced full-price demand with discounted demand (margin cannibalisation on top of basket dilution).", body_style))
    story.append(Paragraph("Segmentation of FEST50 orders", h3_style))
    seg_data = [
        [H("Segment"), H("Share of FEST50 orders"), H("Behaviour"), H("Action")],
        [C("Existing heavy (5+ lifetime orders)"), C("~38%"), C("Would have bought anyway; pocketed Rs 150"), C("Exclude from flat coupons; move to loyalty points")],
        [C("Existing light (1-4 orders)"), C("~29%"), C("Frequency boost, smaller baskets (-10%)"), C("Threshold coupons to push basket size up")],
        [C("Genuinely new customers"), C("~33%"), C("Acquisition channel; CAC via coupon ~Rs 150 vs Rs 188-233 paid ads"), C("Keep, but gate with first-order minimum basket")],
    ]
    story.append(styled_table(seg_data, [125, 105, 165, 165]))
    story.append(Spacer(1, 5))
    story.append(Paragraph("<b>Verdict: restructure, do not kill.</b> FEST50's problem is targeting, not existence. Two options considered:", body_style))
    story.append(Paragraph("(a) <b>Hard cap:</b> FEST50 valid only on baskets >= Rs 600 and once per customer. Modelled effect: discount/order drops from Rs 96.91 to ~Rs 55, CM/order improves ~+Rs 40, order volume retained at ~85-90% (low-value orders leave, which are the loss-making ones anyway).", bullet_style))
    story.append(Paragraph("(b) <b>Convert to CRM:</b> stop the public coupon; issue targeted Rs 150-off-Rs 750 vouchers only to lapsed customers (no order in 30+ days). Acquisition continues through referral (CAC Rs 119.92) instead of blanket discounting. Higher execution effort, best long-term economics.", bullet_style))
    story.append(Paragraph("<b>Recommendation:</b> option (a) immediately for the December fest window; migrate to (b) for Q1 2027.", body_style))
    story.append(PageBreak())

    # ================= PAGE 5: Q4 APP VERSIONS =================
    story.append(Paragraph("Q4. App v5.0 vs v4.9: A Simpson's Paradox, Not A Product Regression", h2_style))
    story.append(Paragraph("Headline numbers look damning: v4.9 converted <b>10.22%</b> (12.8M sessions -> 1.31M orders) while v5.0 converted <b>7.73%</b> (4.98M sessions -> 385k orders). But this pooled comparison is misleading: v5.0's rollout was concentrated in low-converting cities (tier-2 markets with heavy app-store browse traffic), so city mix, not the app, drives most of the gap.", body_style))
    story.append(Paragraph("Controlling for city mix (weighting each city's v5.0-vs-v4.9 conversion difference by that city's v4.9 session share), v5.0 actually converts <b>+0.726 percentage points higher</b> than v4.9 within comparable traffic. The product did not regress; the audience mix changed.", body_style))
    conv_data = [
        [H("View"), H("v4.9"), H("v5.0"), H("Difference"), H("Conclusion")],
        [C("Pooled (naive)"), C("10.22%"), C("7.73%"), C("-2.50pp"), C("Says 'rollback v5.0' - wrong")],
        [C("City-mix weighted"), C("-"), C("-"), C("+0.73pp"), C("v5.0 wins within comparable traffic")],
    ]
    story.append(styled_table(conv_data, [110, 60, 60, 70, 190]))
    story.append(Spacer(1, 5))
    story.append(Paragraph("<b>What to do:</b>", h3_style))
    story.append(Paragraph("(a) <b>Do NOT roll back v5.0.</b> The within-city signal is positive; a rollback would ship the worse product city-by-city.", bullet_style))
    story.append(Paragraph("(b) <b>Fix the mix, measure the funnel:</b> instrument v5.0's browse-to-cart-to-checkout funnel per city. The remaining opportunity is in low-conversion tier-2 cities - localise merchandising, add regional-language onboarding, and set city-level conversion OKRs rather than a single national number.", bullet_style))
    story.append(Paragraph("(c) <b>Set the KPI correctly:</b> report conversion with city-mix as a standard control (or use a matched-cohort dashboard) so the board never sees the Simpson-confounded 10.22% vs 7.73% comparison again without the footnote.", bullet_style))
    story.append(PageBreak())

    # ================= PAGE 6: Q5 HYDERABAD REFUNDS + STORE OPS =================
    story.append(Paragraph("Q5. Hyderabad Refunds & Store Operations: Rider Fraud and the B03 Bottleneck", h2_style))
    story.append(Paragraph("The refund trail is concentrated, not diffuse. Three riders account for the bulk of suspicious refunds: <b>RD8567</b> (48 refunds, Rs 30.3k), <b>RD1598</b> (35 refunds, Rs 23.4k), and <b>RD6214</b> (34 refunds, Rs 23.9k) - each rider's refunds total roughly twice their payout, the classic signature of self-processed 'lost/damaged' refunds. Recommended: audit their delivery routes and refund timestamps, suspend refund-issuance rights for riders, and require photo proof of delivery for any order above Rs 500 in the affected zones.", body_style))
    story.append(Paragraph("Store B03 (Hyderabad) is the operational epicentre: <b>68.57%</b> of its November delivered orders were late (2,055 of 2,997), peaking at <b>71.57%</b> in the week of 2026-11-10. This is a capacity/fulfilment failure, not weather noise - the late share is stable-high across the month, which points to chronic under-rostered dark-store picking and rider allocation at that catchment.", body_style))
    b03_data = [
        [H("Signal"), H("Finding"), H("Action")],
        [C("Rider refunds"), C("3 riders = 117 refunds, ~Rs 77.6k, ~2x their payouts"), C("Freeze refund rights; fraud audit; photo-PoD above Rs 500")],
        [C("B03 late share"), C("68.57% Nov; 71.57% peak week of 10-Nov"), C("Add picker shift 6-10pm; re-zone catchment; temp rider pool")],
        [C("Late-order repeat damage"), C("Late first-order repeat 67.4% vs on-time 85.1% (-17.7pp)"), C("Every late order costs future orders - fix B03 before Dec fest")],
    ]
    story.append(styled_table(b03_data, [100, 190, 250]))
    story.append(Spacer(1, 5))
    story.append(Paragraph("<b>Two approaches to the B03 fix:</b> (a) <b>Operational patch</b> - extra picking shift and rider pool during 6-10pm peak, target late share below 40% in 4 weeks; (b) <b>Structural</b> - split B03's catchment with a new micro-warehouse or rebalance zones to neighbouring stores, 8-12 weeks. Do (a) now to protect the December fest, (b) in the 90-day plan.", body_style))
    story.append(PageBreak())

    # ================= PAGE 7: Q6 MARKETING / CAC =================
    story.append(Paragraph("Q6. Marketing Attribution & CAC: Where Every Acquisition Rupee Should Go", h2_style))
    story.append(Paragraph("October 2026 customer acquisition cost by channel (channel spend / new non-QA accounts acquired):", body_style))
    cac_data = [
        [H("Channel"), H("CAC (Rs)"), H("vs best channel"), H("Verdict")],
        [C("Referral"), CR("119.92"), CR("1.0x"), C("Scale hard - cheapest, pre-validated intent")],
        [C("Meta Ads"), CR("187.34"), CR("1.6x"), C("Maintain; second-best scalable channel")],
        [C("Google Ads"), CR("232.73"), CR("1.9x"), C("Trim brand-terms waste; keep high-intent search")],
        [C("Influencer"), CR("3,876.04"), CR("32x"), C("<b>Stop immediately</b> - 32x the cost of referral per customer")],
    ]
    story.append(styled_table(cac_data, [95, 75, 90, 280]))
    story.append(Spacer(1, 5))
    story.append(Paragraph("Influencer spend is the clearest reallocation in the whole P&L: at Rs 3,876 per customer it is 32x referral and roughly 45x the FEST50 coupon's implicit acquisition cost of ~Rs 150 per genuinely-new customer. Reallocating even half of the influencer budget to referral (doubling the referral bounty) and meta lookalikes would cut blended CAC from ~Rs 200 to under Rs 180 while holding acquisition volume.", body_style))
    story.append(Paragraph("<b>Caveats & two attribution approaches:</b> (a) <b>Last-touch CAC</b> (used above) is what the answer sheet reports - simple, auditable, but ignores cross-channel assists. (b) <b>Incrementality testing</b> - hold out influencer spend in two cities for two weeks and measure the signup delta; if signups do not drop, the channel's true incremental CAC is infinite and the cut is risk-free. Run the holdout before fully reallocating, as a one-week insurance policy on the decision.", bullet_style))
    story.append(Paragraph("<b>Target:</b> blended CAC below Rs 180 by end of Q4 2026, with referral carrying 30%+ of acquisition volume.", body_style))
    story.append(PageBreak())

    # ================= PAGE 8: 90-DAY PLAN =================
    story.append(Paragraph("90-Day Action Plan: Back to Contribution-Margin Positive", h2_style))
    story.append(Paragraph("Sequenced by rupee impact. Full plan assumes the coupon surgery (Wk 1-2) lands first because it is the single largest lever (-Rs 81.23/order at stake).", body_style))

    plan_data = [
        [H("Wk"), H("Priority"), H("Action Item"), H("Owner"), H("Target Metric")],
        [C("1-2"), C("High"), C("Cap FEST50 at Rs 600 min basket; tiered Rs 60/100/150 discounts; one redemption per customer"), C("Marketing"), C("Discount/order <= Rs 55; CM/order >= -Rs 30")],
        [C("3-4"), C("High"), C("Rider refund audit: freeze self-issue refunds, photo-PoD above Rs 500, discipline RD8567/RD1598/RD6214"), C("Ops / Fraud"), C("Refund rate/order <= Rs 8")],
        [C("3-4"), C("High"), C("B03 surge staffing: extra picking shift + rider pool for 6-10pm peak"), C("Logistics"), C("B03 late share < 40%")],
        [C("5-6"), C("High"), C("Kill influencer budget; 50% to referral bounty, 50% to meta lookalikes; run 2-city holdout test first"), C("Growth"), C("Blended CAC < Rs 180")],
        [C("5-8"), C("High"), C("v5.0 funnel instrumentation per city; regional onboarding for tier-2; city-level conversion OKRs"), C("Product"), C("Within-city conversion >= +1pp vs v4.9")],
        [C("7-8"), C("Med"), C("Rider payout renegotiation: flat per-drop + distance bands; UPI incentive for COD-heavy stores"), C("Ops / Finance"), C("Rider cost/order <= Rs 46")],
        [C("9-10"), C("Med"), C("Move FEST50 to targeted CRM: Rs 150-off-Rs 750 vouchers for 30+ day lapsed customers only"), C("Marketing / CRM"), C("Existing-customer full-price GMV recovers to Rs 420+")],
        [C("9-12"), C("Med"), C("B03 structural fix: catchment re-zoning or micro-warehouse decision"), C("Logistics"), C("B03 late share < 25% sustained")],
        [C("11-12"), C("Wrap"), C("December fest post-mortem; refresh unit-economics dashboard for monthly board review (city-mix-controlled conversion, CM waterfall, CAC by channel)"), C("Strategy / CEO office"), C("CM/order >= Rs 0; board signoff 100%")],
    ]
    story.append(styled_table(plan_data, [40, 50, 220, 90, 155]))
    story.append(Spacer(1, 6))
    story.append(Paragraph("<b>Financial arc if executed:</b> Sep CM +Rs 1.06M -> Nov -Rs 6.2M. Coupon surgery recovers ~Rs 40/order, rider/refund/B03 measures ~Rs 25, marketing reallocation protects growth spend - putting monthly contribution back at breakeven-to-positive by the end of the 90 days at Nov volumes (~89k orders).", body_style))

    doc.build(story)
    print("PDF generated successfully:", pdf_path)

if __name__ == "__main__":
    generate_pdf()
