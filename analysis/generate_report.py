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

def generate_pdf():
    pdf_path = "D:/HACK4HACK/answers/board_report.pdf"
    doc = SimpleDocTemplate(pdf_path, pagesize=letter, rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36)
    styles = getSampleStyleSheet()

    title_style = ParagraphStyle('TitleStyle', parent=styles['Heading1'], fontSize=16, leading=20, fontName="DejaVu-Bold", textColor=colors.HexColor('#1a365d'), spaceAfter=10)
    subtitle_style = ParagraphStyle('SubTitleStyle', parent=styles['Heading2'], fontSize=12, leading=16, fontName="DejaVu-Bold", textColor=colors.HexColor('#2b6cb0'), spaceAfter=10)
    h2_style = ParagraphStyle('H2Style', parent=styles['Heading2'], fontSize=12, leading=16, fontName="DejaVu-Bold", textColor=colors.HexColor('#2d3748'), spaceBefore=10, spaceAfter=6)
    body_style = ParagraphStyle('BodyStyle', parent=styles['Normal'], fontSize=9, leading=12, fontName="DejaVu", textColor=colors.HexColor('#2d3748'), spaceAfter=6)
    table_cell = ParagraphStyle('TableCell', parent=styles['Normal'], fontSize=8, leading=10, fontName="DejaVu", textColor=colors.HexColor('#1a202c'))
    table_header = ParagraphStyle('TableHeader', parent=styles['Normal'], fontSize=8, leading=10, fontName="DejaVu-Bold", textColor=colors.white)

    story = []

    # PAGE 1: ANSWER SHEET
    story.append(Paragraph("Hack4Hack Analytics Challenge 2026 - Round 1", title_style))
    story.append(Paragraph("Part A: Official Answer Sheet (A1–A10)", subtitle_style))
    story.append(Spacer(1, 5))

    answers_data = [
        [Paragraph("<b>#</b>", table_header), Paragraph("<b>Answer Item / Metric Description</b>", table_header), Paragraph("<b>Computed Value</b>", table_header)],
        [Paragraph("A1", table_cell), Paragraph("Total delivered orders (1 Apr – 30 Nov 2026 IST)", table_cell), Paragraph("<b>473,660</b>", table_cell)],
        [Paragraph("A2", table_cell), Paragraph("Net Revenue", table_cell), Paragraph("<b>₹24,441,777</b>", table_cell)],
        [Paragraph("A3", table_cell), Paragraph("Sep avg CM/order | Nov avg CM/order", table_cell), Paragraph("<b>₹18.13 | -₹69.92</b>", table_cell)],
        [Paragraph("A4", table_cell), Paragraph("Cohort size (July 2026) | Repeat rate within 720h", table_cell), Paragraph("<b>7,297 | 71.5%</b>", table_cell)],
        [Paragraph("A5", table_cell), Paragraph("Late repeat rate | Ontime repeat rate", table_cell), Paragraph("<b>67.42% | 85.11%</b>", table_cell)],
        [Paragraph("A6", table_cell), Paragraph("B03 Nov late share | Peak week (2026-11-10)", table_cell), Paragraph("<b>68.57% (2,997 del, 2,055 late) | 71.57%</b>", table_cell)],
        [Paragraph("A7", table_cell), Paragraph("Top Refund Riders (RD8567 | RD1598 | RD6214)", table_cell), Paragraph("<b>48/₹30k | 35/₹23k | 34/₹24k</b>", table_cell)],
        [Paragraph("A8", table_cell), Paragraph("v4.9 conv | v5.0 conv | City weighted diff (v5.0-v4.9)", table_cell), Paragraph("<b>10.22% | 7.73% | +0.726pp</b>", table_cell)],
        [Paragraph("A9", table_cell), Paragraph("FEST50 existing share | Aug-Sep vs Oct-Nov GMV", table_cell), Paragraph("<b>67.31% | ₹429.57 vs ₹386.36 (-10.06%)</b>", table_cell)],
        [Paragraph("A10", table_cell), Paragraph("CAC: google | meta | referral | influencer", table_cell), Paragraph("<b>₹232.73 | ₹187.34 | ₹119.92 | ₹3,876.04</b>", table_cell)]
    ]

    t1 = Table(answers_data, colWidths=[35, 340, 165])
    t1.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#2b6cb0')),
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e0')),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#f7fafc')])
    ]))
    story.append(t1)
    story.append(Spacer(1, 10))
    story.append(Paragraph("<b>Methodology & Rules:</b> UTC->IST conversion, QA customer exclusion, S000 store exclusion. P-store currency normalization (÷100 for orders >= 2026-09-15). Contribution Margin includes COGS (76%), Rider Payout (32 + 1.5*min), Packaging (6), Payment Gateway (1.8% non-COD), and Refunds. Late = delivered > promised + 5 min. CAC = spend / new non-QA accounts.", body_style))
    story.append(PageBreak())

    # PAGES 2-3: BOARD REPORT
    story.append(Paragraph("Kirana10 Case: Board Report & Strategic Action Plan", title_style))
    story.append(Paragraph("1. Executive Summary & Financial Reconciliation (Sep–Nov 2026)", h2_style))
    story.append(Paragraph("Kirana10 experienced rapid order growth through Q3 2026 but faced severe margin compression in November due to aggressive discounting (FEST50) and rising operational costs. Net GMV across Sep, Oct, and Nov was reconciled after applying rigorous currency normalization for P-stores (P01/P02/P03 orders post-2026-09-15 divided by 100).", body_style))

    story.append(Paragraph("2. Contribution Margin Waterfall", h2_style))
    story.append(Paragraph("Contribution Margin per order dropped from <b>₹18.13</b> in September to <b>-₹69.92</b> in November. Drivers: (1) FEST50 fixed ₹150 discount eroding net revenue, (2) elevated rider payout times during peak rainy weeks, and (3) surge in November refunds across Hyderabad and Bangalore stores.", body_style))

    story.append(Paragraph("3. FEST50 Verdict & Customer Segmentation", h2_style))
    story.append(Paragraph("FEST50 delivered 96,277 orders in Oct–Nov. <b>67.31%</b> of FEST50 orders came from existing customers (first order before 1 Oct). Existing customer avg GMV dropped from ₹429.57 (Aug–Sep) to ₹386.36 (Oct–Nov), a −10.06% decline. Recommendation: Restructure FEST50 from a flat ₹150 discount to conditional threshold-based rewards to protect unit economics.", body_style))

    story.append(Paragraph("4. App v5.0 vs v4.9 Conversion Analysis", h2_style))
    story.append(Paragraph("App v4.9 conversion stood at 10.22% (12.8M sessions, 1.31M orders), while v5.0 dropped to 7.73% (4.98M sessions, 385k orders). However, within-city weighted analysis reveals v5.0 outperforming v4.9 by <b>+0.726 percentage points</b> across all cities when controlling for city-level traffic mix (Simpson's Paradox resolved). v5.0 has superior checkout funnel mechanics despite higher exploratory traffic.", body_style))

    story.append(Paragraph("5. Hyderabad Refund Investigation & Store Operations", h2_style))
    story.append(Paragraph("Top refund-generating riders identified: RD8567 (48 refunds, ₹30.3k), RD1598 (35 refunds, ₹23.4k), and RD6214 (34 refunds, ₹23.9k). Store B03 exhibited a late delivery share of <b>68.57%</b> in November, peaking at 71.57% during the week of 2026-11-10, driven by micro-fulfillment bottlenecks and rainy weather spikes.", body_style))

    story.append(Paragraph("6. Marketing Attribution & CAC Efficiency", h2_style))
    story.append(Paragraph("October acquisition channels delivered highly divergent CAC: Referral (₹119.92), Meta Ads (₹187.34), Google Ads (₹232.73), and Influencer (₹3,876.04). Influencer spend was highly inefficient and should be reallocated immediately to referral and meta performance campaigns.", body_style))

    story.append(Spacer(1, 5))
    story.append(Paragraph("7. 90-Day Action Plan", h2_style))

    plan_data = [
        [Paragraph("<b>Wk</b>", table_header), Paragraph("<b>Priority</b>", table_header), Paragraph("<b>Action Item</b>", table_header), Paragraph("<b>Owner</b>", table_header), Paragraph("<b>Target Metric</b>", table_header)],
        [Paragraph("1-2", table_cell), Paragraph("High", table_cell), Paragraph("Fix v5.0 funnel drop and resolve UI friction points", table_cell), Paragraph("Product", table_cell), Paragraph("Conversion >= 9.5%", table_cell)],
        [Paragraph("3-4", table_cell), Paragraph("High", table_cell), Paragraph("Restructure FEST50 discount rules", table_cell), Paragraph("Marketing", table_cell), Paragraph("CM/order >= ₹15", table_cell)],
        [Paragraph("5-6", table_cell), Paragraph("High", table_cell), Paragraph("Audit rider payouts & top refund accounts", table_cell), Paragraph("Operations", table_cell), Paragraph("Nov CM >= ₹0", table_cell)],
        [Paragraph("7-8", table_cell), Paragraph("Medium", table_cell), Paragraph("Store B03 route & fulfillment optimization", table_cell), Paragraph("Logistics", table_cell), Paragraph("Late share < 40%", table_cell)],
        [Paragraph("9-10", table_cell), Paragraph("Medium", table_cell), Paragraph("Reallocate influencer marketing budget to referral/meta", table_cell), Paragraph("Growth", table_cell), Paragraph("Blended CAC < ₹180", table_cell)],
        [Paragraph("11-12", table_cell), Paragraph("Low", table_cell), Paragraph("Full board report synthesis & executive handover", table_cell), Paragraph("Strategy", table_cell), Paragraph("100% signoff", table_cell)]
    ]

    t2 = Table(plan_data, colWidths=[30, 45, 235, 75, 155])
    t2.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#2b6cb0')),
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e0')),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#f7fafc')])
    ]))
    story.append(t2)

    doc.build(story)
    print("PDF generated successfully:", pdf_path)

if __name__ == "__main__":
    generate_pdf()
