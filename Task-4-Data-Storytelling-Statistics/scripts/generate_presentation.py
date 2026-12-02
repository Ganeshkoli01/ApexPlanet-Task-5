"""
Day 14: Professional Executive PowerPoint Generator
Creates presentation/Task_4_Final_Presentation.pptx (18 slides, 16:9 corporate design)
using real verified metrics and embedded 300 DPI charts from visualizations/.
"""

from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

BASE_DIR = Path(__file__).resolve().parent.parent
VIZ_DIR = BASE_DIR / "visualizations"
OUT_PATH = BASE_DIR / "presentation" / "Task_4_Final_Presentation.pptx"
OUT_PATH.parent.mkdir(parents=True, exist_ok=True)

# Corporate Color Palette
NAVY = RGBColor(15, 23, 42)        # #0F172A
BLUE = RGBColor(2, 132, 199)       # #0284C7
TEAL = RGBColor(15, 118, 110)      # #0F766E
CORAL = RGBColor(220, 38, 38)      # #DC2626
AMBER = RGBColor(217, 119, 6)      # #D97706
BG_LIGHT = RGBColor(248, 250, 252) # #F8FAFC
WHITE = RGBColor(255, 255, 255)
BORDER = RGBColor(203, 213, 225)   # #CBD5E1
TEXT_DARK = RGBColor(30, 41, 59)   # #1E293B
TEXT_MUTED = RGBColor(100, 116, 139) # #64748B

FONT_NAME = "Calibri"


def set_bg(slide, color: RGBColor) -> None:
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_header(slide, title: str, subtitle: str, page_num: int) -> None:
    set_bg(slide, BG_LIGHT)
    # Top accent bar
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.08))
    bar.fill.solid()
    bar.fill.fore_color.rgb = BLUE
    bar.line.fill.background()

    # Title
    tb = slide.shapes.add_textbox(Inches(0.6), Inches(0.25), Inches(11.5), Inches(0.55))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = FONT_NAME
    p.font.size = Pt(26)
    p.font.bold = True
    p.font.color.rgb = NAVY

    # Subtitle
    stb = slide.shapes.add_textbox(Inches(0.6), Inches(0.78), Inches(11.5), Inches(0.35))
    stf = stb.text_frame
    sp = stf.paragraphs[0]
    sp.text = subtitle
    sp.font.name = FONT_NAME
    sp.font.size = Pt(13)
    sp.font.color.rgb = TEXT_MUTED

    # Footer
    ft = slide.shapes.add_textbox(Inches(0.6), Inches(7.1), Inches(10.0), Inches(0.28))
    fp = ft.text_frame.paragraphs[0]
    fp.text = "ApexPlanet Software Pvt. Ltd. | Data Analytics Internship — Task 4: Data Storytelling & Statistical Validation"
    fp.font.name = FONT_NAME
    fp.font.size = Pt(9.5)
    fp.font.color.rgb = TEXT_MUTED

    pg = slide.shapes.add_textbox(Inches(11.8), Inches(7.1), Inches(0.95), Inches(0.28))
    pp = pg.text_frame.paragraphs[0]
    pp.alignment = PP_ALIGN.RIGHT
    pp.text = f"{page_num} / 18"
    pp.font.name = FONT_NAME
    pp.font.size = Pt(9.5)
    pp.font.bold = True
    pp.font.color.rgb = BLUE


def add_card(slide, left: float, top: float, width: float, height: float, accent: RGBColor = None, fill_color: RGBColor = WHITE):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.adjustments[0] = 0.03
    card.fill.solid()
    card.fill.fore_color.rgb = fill_color
    card.line.color.rgb = BORDER
    card.line.width = Pt(1)
    if accent is not None:
        strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top + 0.08), Inches(0.07), Inches(height - 0.16))
        strip.fill.solid()
        strip.fill.fore_color.rgb = accent
        strip.line.fill.background()
    return card


def add_bullets(slide, left: float, top: float, width: float, height: float, heading: str, bullets: list, heading_color: RGBColor = NAVY, body_size: int = 13) -> None:
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    p0 = tf.paragraphs[0]
    p0.text = heading
    p0.font.name = FONT_NAME
    p0.font.size = Pt(15)
    p0.font.bold = True
    p0.font.color.rgb = heading_color
    p0.space_after = Pt(6)

    for b in bullets:
        p = tf.add_paragraph()
        p.text = f"•  {b}"
        p.font.name = FONT_NAME
        p.font.size = Pt(body_size)
        p.font.color.rgb = TEXT_DARK
        p.space_after = Pt(5)


def add_kpi_tile(slide, left: float, top: float, width: float, height: float, label: str, value: str, note: str, accent: RGBColor = BLUE) -> None:
    add_card(slide, left, top, width, height, accent=accent)
    tb = slide.shapes.add_textbox(Inches(left + 0.2), Inches(top + 0.14), Inches(width - 0.3), Inches(height - 0.24))
    tf = tb.text_frame
    tf.word_wrap = True
    p1 = tf.paragraphs[0]
    p1.text = label.upper()
    p1.font.name = FONT_NAME
    p1.font.size = Pt(10.5)
    p1.font.bold = True
    p1.font.color.rgb = TEXT_MUTED

    p2 = tf.add_paragraph()
    p2.text = value
    p2.font.name = FONT_NAME
    p2.font.size = Pt(24)
    p2.font.bold = True
    p2.font.color.rgb = accent
    p2.space_before = Pt(4)
    p2.space_after = Pt(4)

    p3 = tf.add_paragraph()
    p3.text = note
    p3.font.name = FONT_NAME
    p3.font.size = Pt(11)
    p3.font.color.rgb = TEXT_DARK


def add_table(slide, left: float, top: float, width: float, height: float, headers: list, rows: list, font_size: int = 11) -> None:
    shape = slide.shapes.add_table(len(rows) + 1, len(headers), Inches(left), Inches(top), Inches(width), Inches(height))
    tbl = shape.table
    for c_idx, h in enumerate(headers):
        cell = tbl.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.name = FONT_NAME
        p.font.size = Pt(font_size)
        p.font.bold = True
        p.font.color.rgb = WHITE

    for r_idx, row in enumerate(rows):
        bg_c = WHITE if r_idx % 2 == 0 else RGBColor(241, 245, 249)
        for c_idx, val in enumerate(row):
            cell = tbl.cell(r_idx + 1, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg_c
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.text = str(val)
            p.font.name = FONT_NAME
            p.font.size = Pt(font_size)
            p.font.color.rgb = TEXT_DARK


def build_deck() -> None:
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # SLIDE 1: Title Slide
    s1 = prs.slides.add_slide(blank)
    set_bg(s1, NAVY)
    accent_bar = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.8), Inches(1.4), Inches(0.08))
    accent_bar.fill.solid()
    accent_bar.fill.fore_color.rgb = BLUE
    accent_bar.line.fill.background()

    tb = s1.shapes.add_textbox(Inches(0.8), Inches(2.1), Inches(11.5), Inches(2.2))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Data Storytelling & Statistical Validation"
    p.font.name = FONT_NAME
    p.font.size = Pt(42)
    p.font.bold = True
    p.font.color.rgb = WHITE

    p2 = tf.add_paragraph()
    p2.text = "ApexPlanet Software Pvt. Ltd. — Data Analytics Internship (Task 4)"
    p2.font.name = FONT_NAME
    p2.font.size = Pt(22)
    p2.font.color.rgb = RGBColor(56, 189, 248)
    p2.space_before = Pt(12)

    p3 = tf.add_paragraph()
    p3.text = "Synthesizing ₹139.40M Retail Intelligence (Tasks 1–3) with Hypothesis Testing, T-Tests, Chi-Square, Confidence Intervals & A/B Blueprint"
    p3.font.name = FONT_NAME
    p3.font.size = Pt(15)
    p3.font.color.rgb = RGBColor(203, 213, 225)
    p3.space_before = Pt(16)

    # Bottom badge cards on Title slide
    for idx, (lbl, val) in enumerate([
        ("GROSS REVENUE", "₹139.40M"),
        ("ORDERS AUDITED", "1,000 Orders"),
        ("UNIQUE CUSTOMERS", "947 Buyers"),
        ("STATISTICAL TESTS", "11 Tests + CIs"),
    ]):
        x = 0.8 + idx * 2.95
        card = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(5.3), Inches(2.7), Inches(1.15))
        card.fill.solid()
        card.fill.fore_color.rgb = RGBColor(30, 41, 59)
        card.line.color.rgb = BLUE
        ctb = s1.shapes.add_textbox(Inches(x + 0.2), Inches(5.45), Inches(2.3), Inches(0.9))
        ctf = ctb.text_frame
        cp1 = ctf.paragraphs[0]
        cp1.text = lbl
        cp1.font.name = FONT_NAME
        cp1.font.size = Pt(10)
        cp1.font.bold = True
        cp1.font.color.rgb = RGBColor(148, 163, 184)
        cp2 = ctf.add_paragraph()
        cp2.text = val
        cp2.font.name = FONT_NAME
        cp2.font.size = Pt(20)
        cp2.font.bold = True
        cp2.font.color.rgb = WHITE
        cp2.space_before = Pt(4)

    # SLIDE 2: Project Overview
    s2 = prs.slides.add_slide(blank)
    add_header(s2, "Project Overview", "Connecting Tasks 1, 2, and 3 into a Statistically Validated Executive Narrative", 2)
    add_card(s2, 0.6, 1.35, 3.85, 5.4, accent=BLUE)
    add_bullets(s2, 0.85, 1.55, 3.4, 5.0, "Internship Continuity", [
        "Task 1 (Wrangling): Audited 1,000 orders, flagged ORD100050 reuse & 33 missing values.",
        "Task 2 (SQL & EDA): Built 3NF SQLite warehouse & solved 7 SQL business questions.",
        "Task 3 (Deep-Dive BI): Defined 5 KPIs, cohort matrix, RFM + K-Means, 7-page Streamlit app.",
        "Task 4 (This Deck): Validates findings statistically & translates insights into action.",
    ], BLUE, 12.5)
    add_card(s2, 4.75, 1.35, 7.98, 5.4, accent=TEAL)
    add_table(s2, 5.0, 1.65, 7.45, 4.7,
              ["Task 4 Pillar", "Analytical Methods Used", "Business Outcome"],
              [
                  ["Data Consolidation", "Cross-task reconciliation (`Unknown` City standard)", "Single source of truth (₹139.40M)"],
                  ["Data Storytelling", "10 structured insights + 11-part executive narrative", "Non-technical leadership clarity"],
                  ["Hypothesis Testing", "6 T-Tests (Welch + 1-Sample) & 5 Chi-Square tests", "Separates signal from random noise"],
                  ["Uncertainty & Power", "95% t/Wilson/Bootstrap CIs + Cohen's d + Power", "Quantifies precision & Type II error"],
                  ["A/B Experimentation", "Sample-size plan (5.49% baseline) + labeled sim", "Ready-to-run retention test design"],
              ], font_size=11.5)

    # SLIDE 3: Business Background
    s3 = prs.slides.add_slide(blank)
    add_header(s3, "Business Background", "Multi-Category Retail Operations Across 8 Indian Urban & Tier-2 Markets", 3)
    add_kpi_tile(s3, 0.6, 1.35, 3.85, 1.85, "Product Portfolio", "6 SKUs / 5 Categories", "Electronics (2), Education, Grocery, Furniture, Fashion (1 each)", BLUE)
    add_kpi_tile(s3, 4.75, 1.35, 3.85, 1.85, "Geographic Footprint", "8 Indian Cities", "6 Tier-1 Metros (74.7% rev) + 2 Tier-2 Cities (24.2% rev)", TEAL)
    add_kpi_tile(s3, 8.9, 1.35, 3.83, 1.85, "Customer Base", "947 Unique Buyers", "Ages 18–65 | 51.1% Male / 48.9% Female orders", NAVY)
    add_card(s3, 0.6, 3.5, 12.13, 3.25, accent=BLUE)
    add_bullets(s3, 0.9, 3.7, 11.5, 2.8, "Operating Model & Revenue Context (Jan 1, 2025 – Jan 1, 2026)", [
        "High-ticket, multi-unit order profile: customers buy 1–10 units per order (mean 5.43 units) with unit prices from ₹146 to ₹49,998.",
        "Customer acquisition is steady (~78 new buyers per month across 2025), reaching 947 unique customers and ₹139,399,439.65 gross revenue.",
        "Tier-2 strength is prominent: Patna (₹19.29M) outperforms all metro cities in gross revenue, while Bengaluru leads in AOV (₹153.88K).",
        "Core strategic question: Are we building repeat loyalty, or relying purely on new-customer acquisition?",
    ], NAVY, 13.5)

    # SLIDE 4: Business Problem
    s4 = prs.slides.add_slide(blank)
    add_header(s4, "Business Problem", "Four Structural Challenges Threaten Sustainable Growth & Budget Efficiency", 4)
    problems = [
        ("1. Acute Retention Leakage", "94.51% (895 / 947) customers buy only once; Month-1 cohort retention drops to 0.0%–2.6%. ARPC (₹147.2K) sits barely above AOV (₹139.4K).", CORAL),
        ("2. ₹44.89M Dormant Revenue Pool", "218 At-Risk / Dormant high-spend customers (32.20% of historical revenue) have been inactive for ~290 days without targeted win-back.", AMBER),
        ("3. Category & Regional Imbalance", "Electronics holds 36.43% revenue share vs. Fashion at 14.23%; Patna leads Gaya by ₹4.91M; Q3 dips to ₹30.37M before Q4's ₹37.43M surge.", BLUE),
        ("4. Unvalidated Assumptions & Data Bugs", "Leadership needs statistical proof before funding promos—plus fixes for reused Order_ID (ORD100050 × 9) and 13 missing City rows (₹1.54M).", TEAL),
    ]
    for idx, (ttl, desc, col) in enumerate(problems):
        r, c = divmod(idx, 2)
        x = 0.6 + c * 6.2
        y = 1.4 + r * 2.75
        add_card(s4, x, y, 5.93, 2.5, accent=col)
        add_bullets(s4, x + 0.25, y + 0.22, 5.45, 2.1, ttl, [desc], col, 13.5)

    # SLIDE 5: Dataset Overview
    s5 = prs.slides.add_slide(blank)
    add_header(s5, "Dataset Overview & Data Governance", "100% Revenue Preserved (₹139,399,439.65) Through Transparent Auditing", 5)
    add_table(s5, 0.6, 1.35, 12.13, 2.5,
              ["Audit Checkpoint", "Raw Excel (Sales_Dataset)", "Task 4 Clean Standard", "Governance Rule Applied"],
              [
                  ["Row & Column Count", "1,000 rows × 12 cols", "1,000 rows × 37 cols", "Preserved 100% of orders; added RFM + calendar features"],
                  ["Missing Values", "33 (20 Age, 13 City)", "0 missing cells", "Age imputed w/ median (41); City kept as 'Unknown' (flags kept)"],
                  ["Primary Key Integrity", "992 unique (ORD100050 × 9)", "1,000 unique Order_IDs", "Disambiguated ORD100050_1.._9 without dropping valid sales"],
                  ["Outliers & Arithmetic", "19 orders > ₹438.7K", "0 math mismatches", "Flagged high-ticket IQR outliers; verified Qty × Price == Total_Sales"],
              ], font_size=11)
    add_card(s5, 0.6, 4.15, 12.13, 2.6, accent=TEAL)
    add_bullets(s5, 0.9, 4.35, 11.5, 2.2, "Data Honesty & Scope Boundaries", [
        "Observation window: Jan 1, 2025 – Jan 1, 2026 (995 orders in 2025; 5 orders on 2026-01-01 excluded from 2025 quarterly/monthly trends).",
        "City standard reconciliation: Adopted Task 3's 'Unknown' label for 13 missing cities rather than Task 2's Patna mode-imputation.",
        "Excluded unsupported metrics: Conversion Rate (no traffic logs) and Gross Margin (no COGS/discount columns) are excluded to avoid fabrication.",
    ], TEAL, 12.5)

    # SLIDE 6: Analysis Methodology
    s6 = prs.slides.add_slide(blank)
    add_header(s6, "Analysis Methodology", "End-to-End 4-Stage Pipeline Combining BI Engineering and Statistical Rigor", 6)
    stages = [
        ("Stage 1: Wrangling", "Task 1", ["Schema & type audit", "Missingness & outlier flags", "Arithmetic validation"], NAVY),
        ("Stage 2: SQL & EDA", "Task 2", ["3NF SQLite warehouse", "7 CTE/Window SQL queries", "Univariate/Bivariate EDA"], BLUE),
        ("Stage 3: Deep-Dive BI", "Task 3", ["5 validated KPIs", "Cohort retention matrix", "RFM + K-Means (0.4336)"], TEAL),
        ("Stage 4: Validation", "Task 4", ["Assumption checks", "6 T-Tests & 5 Chi-Square", "95% CIs, Power & A/B Plan"], CORAL),
    ]
    for i, (st, tag, items, col) in enumerate(stages):
        x = 0.6 + i * 3.1
        add_card(s6, x, 1.5, 2.85, 3.6, accent=col)
        add_bullets(s6, x + 0.2, 1.7, 2.45, 3.2, f"{st}\n({tag})", items, col, 12.5)
    add_card(s6, 0.6, 5.4, 12.13, 1.35, accent=NAVY)
    add_bullets(s6, 0.85, 5.55, 11.6, 1.05, "Statistical Guardrails Applied", [
        "Shapiro-Wilk confirmed right-skewed Total_Sales (W=0.9064, p<0.001) → paired Welch's T-Tests (CLT, n≥105) with Mann-Whitney U & 10k Bootstrap CIs.",
        "Every Chi-Square test verified expected cell counts ≥ 5 (100% met); statistical significance never conflated with causation.",
    ], NAVY, 12)

    # SLIDE 7: Important KPIs
    s7 = prs.slides.add_slide(blank)
    add_header(s7, "Important KPIs", "Strong Order Monetization Offset by Critical 5.49% Repeat Customer Rate", 7)
    add_kpi_tile(s7, 0.6, 1.35, 3.85, 2.2, "Total Gross Revenue", "₹139.40M", "Exact: ₹139,399,439.65 across 1,000 orders", NAVY)
    add_kpi_tile(s7, 4.75, 1.35, 3.85, 2.2, "Average Order Value (AOV)", "₹139,399", "95% CI: [₹132,319, ₹146,480] | Exceeds ₹125K target", BLUE)
    add_kpi_tile(s7, 8.9, 1.35, 3.83, 2.2, "Average Basket Size", "5.43 Units", "5,435 total units | 95% CI: [5.26, 5.61]", TEAL)
    add_kpi_tile(s7, 0.6, 3.9, 5.9, 2.6, "Repeat Customer Rate (Primary Bottleneck)", "5.49% (52 / 947)", "95% Wilson CI: [4.21%, 7.13%] — far below 15% benchmark. 895 customers (94.51%) purchased once.", CORAL)
    add_kpi_tile(s7, 6.83, 3.9, 5.9, 2.6, "Avg Revenue Per Customer (ARPC)", "₹147,201", "Only +5.6% above AOV (₹139,399) because repeat frequency is nearly flat at 1.06 orders/customer.", AMBER)

    # SLIDE 8: Key Business Insights
    s8 = prs.slides.add_slide(blank)
    add_header(s8, "Key Business Insights", "Top 6 Insights Extracted from Consolidated Transaction, Cohort & RFM Data", 8)
    insights = [
        ("1. Retention Is the Core Leak", "94.51% single-order buyers; Month-1 cohort retention sits at 0.0%–2.6%, with sporadic festive reactivation (4.49% in Month 9).", CORAL),
        ("2. 32.2% Revenue in Dormant Pool", "218 At-Risk / Dormant accounts hold ₹44.89M historical spend (~290 days inactive); top win-back target.", AMBER),
        ("3. 135 Recent Big-Ticket Buyers", "Big-Ticket Recent segment spent ₹34.13M (24.48%) at ₹252.8K avg within ~69 days—fastest repeat conversion pool.", BLUE),
        ("4. Electronics Wins on SKU Count", "Electronics leads (36.43%, ₹50.78M) via 2 SKUs (Laptop, Mobile); single-SKU Book (₹25.03M) matches Laptop/Mobile individually.", TEAL),
        ("5. Tier-2 Patna Outperforms Metros", "Patna leads revenue (₹19.29M), Bengaluru leads AOV (₹153.9K), while Gaya lags by ₹4.91M and Pune has low volume (99 orders).", NAVY),
        ("6. Q3 Trough vs. Q4 Festive Surge", "Aug–Sep averaged ₹9.3M/mo before +36.18% Oct rebound, Nov peak AOV (₹164.0K), and Dec peak orders (98).", BLUE),
    ]
    for idx, (t, d, c) in enumerate(insights):
        row, col = divmod(idx, 2)
        x = 0.6 + col * 6.2
        y = 1.35 + row * 1.85
        add_card(s8, x, y, 5.93, 1.65, accent=c)
        add_bullets(s8, x + 0.22, y + 0.14, 5.5, 1.4, t, [d], c, 11.5)

    # SLIDE 9: Business Performance Analysis
    s9 = prs.slides.add_slide(blank)
    add_header(s9, "Business Performance Analysis", "Monthly Seasonality (Q3 Dip vs. Q4 Recovery) and City Revenue Footprint", 9)
    add_card(s9, 0.55, 1.35, 6.0, 4.45)
    s9.shapes.add_picture(str(VIZ_DIR / "02_monthly_revenue_trajectory.png"), Inches(0.65), Inches(1.48), width=Inches(5.8))
    add_card(s9, 6.78, 1.35, 6.0, 4.45)
    s9.shapes.add_picture(str(VIZ_DIR / "04_city_performance_consolidated.png"), Inches(6.88), Inches(1.48), width=Inches(5.8))
    add_card(s9, 0.55, 5.95, 12.23, 1.0, accent=BLUE)
    add_bullets(s9, 0.8, 6.02, 11.8, 0.85, "Performance Takeaway", [
        "Q4-2025 (₹37.43M, 259 orders) outperformed Q3-2025 (₹30.37M, 237 orders) by +₹7.05M. Patna (₹19.29M) leads city revenue; Bengaluru leads AOV (₹153.9K).",
    ], NAVY, 12)

    # SLIDE 10: Customer & Category Analysis
    s10 = prs.slides.add_slide(blank)
    add_header(s10, "Customer & Category Analysis", "Electronics SKU Advantage and High-Value Dormant/Recent RFM Concentration", 10)
    add_card(s10, 0.55, 1.35, 6.0, 4.45)
    s10.shapes.add_picture(str(VIZ_DIR / "01_consolidated_category_revenue.png"), Inches(0.65), Inches(1.48), width=Inches(5.8))
    add_card(s10, 6.78, 1.35, 6.0, 4.45)
    s10.shapes.add_picture(str(VIZ_DIR / "03_rfm_segment_revenue.png"), Inches(6.88), Inches(1.48), width=Inches(5.8))
    add_card(s10, 0.55, 5.95, 12.23, 1.0, accent=CORAL)
    add_bullets(s10, 0.8, 6.02, 11.8, 0.85, "Segment Priority", [
        "At-Risk / Dormant (218 customers, ₹44.89M) + Big-Ticket Recent (135 customers, ₹34.13M) represent 56.68% of total historical revenue.",
    ], CORAL, 12)

    # SLIDE 11: Hypothesis Testing Methodology
    s11 = prs.slides.add_slide(blank)
    add_header(s11, "Hypothesis Testing Methodology", "Structured Framework Across 6 T-Tests and 5 Chi-Square Tests (α = 0.05)", 11)
    add_table(s11, 0.6, 1.35, 12.13, 3.85,
              ["Family", "Hypotheses Tested", "Statistical Methods", "Assumptions Verified"],
              [
                  ["One-Sample T-Test", "H-T6: National AOV vs. ₹125,000 target", "scipy.stats.ttest_1samp + DescrStatsW", "n = 1,000 (CLT holds strongly)"],
                  ["Welch's 2-Sample T-Tests", "H-T1 Loyalty | H-T2 Q4 vs Q3 | H-T3 Weekday/end | H-T4 Elec | H-T5 City Tier", "Welch t-test (unequal var) + Mann-Whitney U + Cohen's d", "Levene's variance p ≥ 0.24; n ≥ 105 per group; excluded 13 'Unknown' in H-T5 & 5 Jan-26 rows in H-T2"],
                  ["Chi-Square Independence", "H-C1 Gender×Cat | H-C2 CityTier×Cat | H-C3 Age×Cat | H-C4 Qtr×SalesTier | H-C5 Loyalty×SalesTier", "chi2_contingency + Cramér's V effect size", "100% of cells had expected freq ≥ 5 (min expected = 11.45)"],
                  ["Intervals & Power", "National AOV, Repeat Rate, Category/City AOVs, Achieved Power", "95% t-CI, Wilson score CI, 10k Bootstrap, TTestIndPower", "Explicitly evaluates Type II error (β) and practical effect size"],
              ], font_size=11)
    add_card(s11, 0.6, 5.45, 12.13, 1.3, accent=TEAL)
    add_bullets(s11, 0.85, 5.58, 11.6, 1.05, "Interpretation Standard", [
        "A p-value measures how surprising the data is under H0—it is NOT P(H0 is true). Statistically significant associations do NOT prove causation without an A/B test.",
    ], TEAL, 12.5)

    # SLIDE 12: T-Test Results
    s12 = prs.slides.add_slide(blank)
    add_header(s12, "Day 8 — T-Test Results", "National AOV Significantly Beats ₹125K Benchmark; Segment Ticket Gaps Are Noise", 12)
    add_table(s12, 0.55, 1.35, 6.2, 5.3,
              ["ID", "Comparison", "Diff (₹)", "t-stat", "p-value", "Result"],
              [
                  ["H-T6", "AOV vs ₹125K Target", "+14,399", "3.991", "0.00007", "Reject H0 (Sig.)"],
                  ["H-T1", "Repeat vs One-Time", "+16,354", "1.300", "0.1960", "Fail to Reject"],
                  ["H-T2", "Q4-25 vs Q3-25", "+16,349", "1.613", "0.1075", "Fail to Reject"],
                  ["H-T3", "Weekday vs Weekend", "+8,661", "1.091", "0.2757", "Fail to Reject"],
                  ["H-T4", "Elec vs Non-Elec", "+6,258", "0.818", "0.4137", "Fail to Reject"],
                  ["H-T5", "Tier-1 vs Tier-2", "+8,159", "1.027", "0.3050", "Fail to Reject"],
              ], font_size=10.5)
    add_card(s12, 6.95, 1.35, 5.83, 4.1)
    s12.shapes.add_picture(str(VIZ_DIR / "05_t_test_mean_differences_ci.png"), Inches(7.03), Inches(1.48), width=Inches(5.67))
    add_card(s12, 6.95, 5.58, 5.83, 1.07, accent=BLUE)
    add_bullets(s12, 7.15, 5.65, 5.45, 0.95, "Key Takeaway", [
        "Every two-sample 95% CI crosses zero (p > 0.10), confirming ticket size is uniform across segments.",
    ], BLUE, 11.5)

    # SLIDE 13: Chi-Square Test Results
    s13 = prs.slides.add_slide(blank)
    add_header(s13, "Day 9 — Chi-Square Test Results", "All 5 Independence Assumptions Met (100% Cells ≥ 5); No Strong Segment Bias", 13)
    add_table(s13, 0.55, 1.35, 5.55, 5.3,
              ["ID", "Variables", "χ² (dof)", "p-value", "Cramér's V", "Conclusion"],
              [
                  ["H-C1", "Gender × Category", "9.09 (4)", "0.0588", "0.0954", "Independent"],
                  ["H-C2", "City_Tier × Category", "2.24 (4)", "0.6911", "0.0477", "Independent"],
                  ["H-C3", "Age_Group × Category", "10.54 (16)", "0.8372", "0.0513", "Independent"],
                  ["H-C4", "Quarter_25 × SalesTier", "7.94 (9)", "0.5398", "0.0516", "Independent"],
                  ["H-C5", "Loyalty × SalesTier", "2.21 (3)", "0.5298", "0.0470", "Independent"],
              ], font_size=10.5)
    add_card(s13, 6.3, 1.35, 6.48, 3.65)
    s13.shapes.add_picture(str(VIZ_DIR / "06_chi_square_contingency_heatmaps.png"), Inches(6.38), Inches(1.48), width=Inches(6.32))
    add_card(s13, 6.3, 5.15, 6.48, 1.5, accent=TEAL)
    add_bullets(s13, 6.5, 5.25, 6.1, 1.3, "Business Implication", [
        "Product category demand is consistent across Gender, Age, and City Tier (V < 0.10).",
        "Tier-2 buyers purchase the same product mix as metros—stock full catalogs in Tier-2 hubs.",
    ], TEAL, 11.5)

    # SLIDE 14: Confidence Interval & Statistical Validation
    s14 = prs.slides.add_slide(blank)
    add_header(s14, "Day 10 — Confidence Intervals & Statistical Power", "Precision Bounds Confirm Strong AOV, Low Repeat Rate & High Variance Noise", 14)
    add_card(s14, 0.55, 1.35, 6.4, 5.3)
    s14.shapes.add_picture(str(VIZ_DIR / "07_city_aov_confidence_intervals.png"), Inches(0.65), Inches(1.5), width=Inches(6.2))
    add_card(s14, 7.15, 1.35, 5.63, 2.55, accent=BLUE)
    add_bullets(s14, 7.38, 1.5, 5.2, 2.3, "95% Confidence Intervals (Bootstrap & t / Wilson)", [
        "National AOV: ₹139,399 [₹132,319, ₹146,480] (Boot: [₹132.4K, ₹146.2K]).",
        "Repeat Rate: 5.49% — Wilson 95% CI [4.21%, 7.13%].",
        "Basket Size: 5.43 units/order — 95% CI [5.26, 5.61].",
    ], BLUE, 12)
    add_card(s14, 7.15, 4.1, 5.63, 2.55, accent=AMBER)
    add_bullets(s14, 7.38, 4.25, 5.2, 2.3, "Power & Type II Error Audit", [
        "High order variance (SD ≈ ₹114K) gave 13%–36% power for small effects (d=0.05–0.14).",
        "Detecting small ticket differences (d=0.14) requires ~750 orders/group; medium effects (d=0.30) need 176/group.",
    ], AMBER, 12)

    # SLIDE 15: Main Findings (Validated vs. Non-Significant)
    s15 = prs.slides.add_slide(blank)
    add_header(s15, "Main Findings — What Statistical Validation Proved", "Separating Actionable Business Drivers from Non-Significant Sample Noise", 15)
    add_card(s15, 0.6, 1.35, 5.95, 5.3, accent=TEAL)
    add_bullets(s15, 0.85, 1.55, 5.45, 4.9, "CONFIRMED BY DATA & STATISTICS", [
        "Basket value is genuinely strong: ₹139.4K AOV beats ₹125K target (p = 0.000071).",
        "Retention is critically low: 5.49% repeat rate (upper 95% CI 7.13% vs 15% benchmark).",
        "Electronics leads (36.43%) due to 2 SKUs, NOT higher order values (H-T4 p = 0.4137).",
        "Purchasing power & category mix are uniform across Gender, Age & City Tier (p > 0.05).",
        "56.68% of revenue sits in At-Risk/Dormant (₹44.9M) & Big-Ticket Recent (₹34.1M).",
    ], TEAL, 12.5)
    add_card(s15, 6.78, 1.35, 5.95, 5.3, accent=CORAL)
    add_bullets(s15, 7.03, 1.55, 5.45, 4.9, "NOT STATISTICALLY SIGNIFICANT (AVOID OVER-REACTING)", [
        "Weekday vs. Weekend AOV gap (₹8.7K, p = 0.2757): Do NOT cut weekend prices.",
        "Repeat vs. One-Time AOV gap (₹16.4K, p = 0.1960): Model repeat ROI conservatively at ₹139.4K AOV.",
        "Q4 vs. Q3 per-order AOV gap (₹16.3K, p = 0.1075): Q3 lag is a combined volume + AOV dip.",
        "Demographic category targeting: Age (p=0.837) & Gender (p=0.059) show negligible Cramér's V (< 0.10).",
    ], CORAL, 12.5)

    # SLIDE 16: Business Recommendations
    s16 = prs.slides.add_slide(blank)
    add_header(s16, "Business Recommendations", "Prioritized 90-Day Action Plan Grounded in Statistical Evidence", 16)
    recs = [
        ("IMMEDIATE (Days 1–30)", [
            "P1: Launch A/B-tested 30-day post-purchase cross-sell trigger for Big-Ticket Recent (135 buyers).",
            "P1: Enforce unique UUID Order_ID & mandatory City validation at checkout (fixes 22+ records).",
        ], CORAL),
        ("SHORT-TERM (Days 31–60)", [
            "P1: Deploy win-back incentives for 218 At-Risk / Dormant accounts (₹44.89M pool).",
            "P2: Launch VIP loyalty tier protecting 52 repeat customers (₹16.17M, 11.6% rev).",
            "P2: Shift promo spend from weekday/demographic splits to RFM behavioral triggers.",
        ], BLUE),
        ("LONG-TERM (Days 61–90+)", [
            "P2: Replicate Patna's playbook in Gaya (-₹4.91M gap) & scale Pune high-AOV acquisition.",
            "P3: Add 2–3 SKUs in Fashion & Furniture; run Q3 mid-year bundle campaigns.",
            "P3: Instrument COGS & web funnel logs to track Gross Margin & Conversion Rate.",
        ], TEAL),
    ]
    for i, (ttl, items, col) in enumerate(recs):
        x = 0.6 + i * 4.15
        add_card(s16, x, 1.4, 3.88, 5.25, accent=col)
        add_bullets(s16, x + 0.22, 1.65, 3.45, 4.8, ttl, items, col, 12)

    # SLIDE 17: Business Impact & A/B Blueprint
    s17 = prs.slides.add_slide(blank)
    add_header(s17, "Expected Business Impact & A/B Experiment Blueprint", "Conservative Revenue Upside + Sample-Size Plan (No Fabricated Historical A/B Test)", 17)
    add_table(s17, 0.55, 1.35, 6.2, 3.2,
              ["Initiative", "Conservative Target", "Expected Impact"],
              [
                  ["30-Day Trigger (135 Recent)", "20% convert @ ₹139.4K AOV", "~₹3.76M incremental"],
                  ["Dormant Win-Back (218 Accts)", "10% reactivate @ ₹139.4K", "~₹3.07M recovered"],
                  ["Gaya & Pune Regional Growth", "50% Gaya gap + 25% Pune lift", "~₹6.1M run-rate"],
                  ["Combined Retention + Geo Upside", "Phased 90-day rollout", "~₹8M–₹12M+ total"],
              ], font_size=11)
    add_card(s17, 0.55, 4.75, 6.2, 1.9, accent=TEAL)
    add_bullets(s17, 0.78, 4.9, 5.75, 1.65, "Real-World A/B Sample Size Plan (5.49% Baseline)", [
        "Detecting +5.0 pp lift (5.49% → 10.49%) at 80% power (α=0.05) requires 451 customers/arm (902 total).",
        "Right chart shows a clearly labeled simulated evaluation (n=500/arm, z=4.65, p<0.001).",
    ], TEAL, 11.5)
    add_card(s17, 6.95, 1.35, 5.83, 5.3)
    s17.shapes.add_picture(str(VIZ_DIR / "08_simulated_ab_test_demo.png"), Inches(7.05), Inches(1.6), width=Inches(5.62))

    # SLIDE 18: Conclusion & Thank You
    s18 = prs.slides.add_slide(blank)
    set_bg(s18, NAVY)
    bar18 = s18.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.6), Inches(1.4), Inches(0.08))
    bar18.fill.solid()
    bar18.fill.fore_color.rgb = BLUE
    bar18.line.fill.background()

    tb18 = s18.shapes.add_textbox(Inches(0.8), Inches(1.9), Inches(11.7), Inches(1.4))
    tf18 = tb18.text_frame
    tf18.word_wrap = True
    p18 = tf18.paragraphs[0]
    p18.text = "Conclusion & Thank You"
    p18.font.name = FONT_NAME
    p18.font.size = Pt(40)
    p18.font.bold = True
    p18.font.color.rgb = WHITE
    p18_sub = tf18.add_paragraph()
    p18_sub.text = "Customers already trust us with ₹139.4K baskets across every city and demographic. Now we win by turning 1-time buyers into repeat customers—validated through controlled experimentation."
    p18_sub.font.name = FONT_NAME
    p18_sub.font.size = Pt(16)
    p18_sub.font.color.rgb = RGBColor(203, 213, 225)
    p18_sub.space_before = Pt(12)

    for idx, (lbl, val) in enumerate([
        ("VALIDATED BASELINE", "₹139.40M | 5.49% Repeat"),
        ("STATISTICAL RIGOR", "11 Tests | 95% CIs | Power"),
        ("NEXT STEP", "A/B Test 30-Day Trigger"),
    ]):
        x = 0.8 + idx * 4.0
        card = s18.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(4.4), Inches(3.7), Inches(1.3))
        card.fill.solid()
        card.fill.fore_color.rgb = RGBColor(30, 41, 59)
        card.line.color.rgb = BLUE
        ctb = s18.shapes.add_textbox(Inches(x + 0.25), Inches(4.6), Inches(3.2), Inches(0.95))
        ctf = ctb.text_frame
        cp1 = ctf.paragraphs[0]
        cp1.text = lbl
        cp1.font.name = FONT_NAME
        cp1.font.size = Pt(10.5)
        cp1.font.bold = True
        cp1.font.color.rgb = RGBColor(56, 189, 248)
        cp2 = ctf.add_paragraph()
        cp2.text = val
        cp2.font.name = FONT_NAME
        cp2.font.size = Pt(18)
        cp2.font.bold = True
        cp2.font.color.rgb = WHITE
        cp2.space_before = Pt(6)

    ft18 = s18.shapes.add_textbox(Inches(0.8), Inches(6.5), Inches(11.7), Inches(0.4))
    fp18 = ft18.text_frame.paragraphs[0]
    fp18.text = "Thank You! Questions & Discussion | ApexPlanet Software Pvt. Ltd. — Data Analytics Internship Task 4"
    fp18.font.name = FONT_NAME
    fp18.font.size = Pt(13)
    fp18.font.color.rgb = RGBColor(148, 163, 184)

    prs.save(OUT_PATH)
    print(f"Presentation saved successfully: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build_deck()
