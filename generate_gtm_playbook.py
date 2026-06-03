"""
Yardmaster GTM Playbook generator.

Builds a multi-page reportlab PDF synthesizing:
- Unity Partners' market mapping (Detroit / Columbus / Cleveland-Erie, $278M TAM)
- Strategic call transcript (Yardmaster <> Kinetyca onboarding, 2026-05-28)
- UVP & Offer document
- BD Assessment Y
- Top-of-Funnel BRD (CoStar enrichment, HubSpot field mapping)
- Yardmaster.com (services, certifications, social proof claims)

Output: clients/yardmaster/gtm-playbook/Yardmaster_GTM_Playbook_June2026.pdf
"""

from pathlib import Path

from reportlab.lib.colors import HexColor, white
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    NextPageTemplate,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

OUTPUT_PATH = Path(__file__).parent / "gtm-playbook" / "Yardmaster_GTM_Playbook_June2026.pdf"
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

# Brand palette: deep green + warm gray (commercial landscaping)
DEEP_GREEN = HexColor("#1F4D2C")
SOFT_GREEN = HexColor("#E8F0EA")
ACCENT_ORANGE = HexColor("#C0593B")
INK = HexColor("#1A1A1A")
MUTED = HexColor("#555555")
RULE = HexColor("#CFCFCF")
PAGE_W, PAGE_H = LETTER
MARGIN = 0.9 * inch
USABLE_W = PAGE_W - 2 * MARGIN  # 6.7 in


# ---------- Styles ----------
base = getSampleStyleSheet()
styles = {
    "cover_title": ParagraphStyle(
        "cover_title", parent=base["Title"], fontName="Helvetica-Bold",
        fontSize=40, leading=46, textColor=DEEP_GREEN, alignment=TA_CENTER,
    ),
    "cover_sub": ParagraphStyle(
        "cover_sub", parent=base["Normal"], fontName="Helvetica",
        fontSize=16, leading=22, textColor=INK, alignment=TA_CENTER,
    ),
    "cover_client": ParagraphStyle(
        "cover_client", parent=base["Title"], fontName="Helvetica-Bold",
        fontSize=54, leading=60, textColor=INK, alignment=TA_CENTER,
    ),
    "cover_meta": ParagraphStyle(
        "cover_meta", parent=base["Normal"], fontName="Helvetica",
        fontSize=11, leading=15, textColor=MUTED, alignment=TA_CENTER,
    ),
    "h1": ParagraphStyle(
        "h1", parent=base["Heading1"], fontName="Helvetica-Bold",
        fontSize=22, leading=26, textColor=DEEP_GREEN, spaceBefore=2, spaceAfter=10,
    ),
    "h2": ParagraphStyle(
        "h2", parent=base["Heading2"], fontName="Helvetica-Bold",
        fontSize=14, leading=18, textColor=DEEP_GREEN, spaceBefore=12, spaceAfter=6,
    ),
    "h3": ParagraphStyle(
        "h3", parent=base["Heading3"], fontName="Helvetica-Bold",
        fontSize=11.5, leading=15, textColor=ACCENT_ORANGE, spaceBefore=8, spaceAfter=4,
    ),
    "body": ParagraphStyle(
        "body", parent=base["Normal"], fontName="Helvetica",
        fontSize=10, leading=14, textColor=INK, spaceAfter=6,
    ),
    "body_small": ParagraphStyle(
        "body_small", parent=base["Normal"], fontName="Helvetica",
        fontSize=9, leading=12, textColor=INK, spaceAfter=4,
    ),
    "bullet": ParagraphStyle(
        "bullet", parent=base["Normal"], fontName="Helvetica",
        fontSize=10, leading=14, textColor=INK, leftIndent=14, bulletIndent=2, spaceAfter=2,
    ),
    "callout": ParagraphStyle(
        "callout", parent=base["Normal"], fontName="Helvetica-Oblique",
        fontSize=10, leading=14, textColor=DEEP_GREEN, spaceAfter=6,
    ),
    "muted": ParagraphStyle(
        "muted", parent=base["Normal"], fontName="Helvetica",
        fontSize=9, leading=12, textColor=MUTED, spaceAfter=4,
    ),
    "table_cell": ParagraphStyle(
        "table_cell", parent=base["Normal"], fontName="Helvetica",
        fontSize=9, leading=12, textColor=INK,
    ),
    "table_cell_bold": ParagraphStyle(
        "table_cell_bold", parent=base["Normal"], fontName="Helvetica-Bold",
        fontSize=9, leading=12, textColor=INK,
    ),
    "table_header": ParagraphStyle(
        "table_header", parent=base["Normal"], fontName="Helvetica-Bold",
        fontSize=9.5, leading=12, textColor=white,
    ),
}


# ---------- Page templates ----------
def _on_content_page(canvas, doc):
    canvas.saveState()
    # Footer
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(MUTED)
    canvas.drawString(MARGIN, 0.5 * inch, "Yardmaster — GTM Playbook")
    canvas.drawRightString(PAGE_W - MARGIN, 0.5 * inch, f"Page {doc.page - 1}")
    canvas.drawCentredString(PAGE_W / 2, 0.5 * inch, "CONFIDENTIAL — Internal Use Only")
    # Rule
    canvas.setStrokeColor(RULE)
    canvas.setLineWidth(0.4)
    canvas.line(MARGIN, 0.7 * inch, PAGE_W - MARGIN, 0.7 * inch)
    canvas.restoreState()


def _on_cover(canvas, doc):
    canvas.saveState()
    # Top green band
    canvas.setFillColor(DEEP_GREEN)
    canvas.rect(0, PAGE_H - 1.0 * inch, PAGE_W, 1.0 * inch, fill=1, stroke=0)
    # Bottom band
    canvas.setFillColor(DEEP_GREEN)
    canvas.rect(0, 0, PAGE_W, 0.5 * inch, fill=1, stroke=0)
    canvas.restoreState()


def build_doc():
    doc = BaseDocTemplate(
        str(OUTPUT_PATH),
        pagesize=LETTER,
        leftMargin=MARGIN, rightMargin=MARGIN,
        topMargin=MARGIN, bottomMargin=MARGIN,
        title="Yardmaster GTM Playbook",
        author="Kinetyca",
    )
    frame_cover = Frame(MARGIN, MARGIN, USABLE_W, PAGE_H - 2 * MARGIN, id="cover")
    frame_content = Frame(MARGIN, MARGIN, USABLE_W, PAGE_H - 2 * MARGIN, id="content")
    doc.addPageTemplates([
        PageTemplate(id="cover", frames=[frame_cover], onPage=_on_cover),
        PageTemplate(id="content", frames=[frame_content], onPage=_on_content_page),
    ])
    return doc


# ---------- Helpers ----------
def P(text, style="body"):
    return Paragraph(text, styles[style])


def bullets(items, style="bullet"):
    return [Paragraph(f"&bull;&nbsp; {x}", styles[style]) for x in items]


def section_title(text):
    return P(text, "h1")


def subsection(text):
    return P(text, "h2")


def sub3(text):
    return P(text, "h3")


def make_table(rows, col_widths, header_bg=DEEP_GREEN, header_text="white",
               body_pad=4, row_bg=None, hdr_height=None):
    """rows: list of lists. First row is header. Cells must be Paragraph or str."""
    wrapped = []
    for i, row in enumerate(rows):
        wrapped_row = []
        for cell in row:
            if isinstance(cell, str):
                if i == 0:
                    wrapped_row.append(Paragraph(cell, styles["table_header"]))
                else:
                    wrapped_row.append(Paragraph(cell, styles["table_cell"]))
            else:
                wrapped_row.append(cell)
        wrapped.append(wrapped_row)

    t = Table(wrapped, colWidths=col_widths, repeatRows=1)
    cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("TEXTCOLOR", (0, 0), (-1, 0), white),
        ("ALIGN", (0, 0), (-1, -1), "LEFT"),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), body_pad + 2),
        ("RIGHTPADDING", (0, 0), (-1, -1), body_pad + 2),
        ("TOPPADDING", (0, 0), (-1, -1), body_pad),
        ("BOTTOMPADDING", (0, 0), (-1, -1), body_pad),
        ("LINEBELOW", (0, 0), (-1, 0), 0.8, white),
        ("LINEBELOW", (0, 1), (-1, -2), 0.3, RULE),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [white, SOFT_GREEN]),
    ]
    t.setStyle(TableStyle(cmds))
    return t


# =====================================================================
# CONTENT
# =====================================================================
story = []

# --- COVER ---
story.append(Spacer(1, 1.6 * inch))
story.append(P("Go-To-Market Playbook", "cover_title"))
story.append(Spacer(1, 0.4 * inch))
story.append(P("YARDMASTER", "cover_client"))
story.append(Spacer(1, 0.2 * inch))
story.append(P("Commercial Landscaping &amp; Grounds Maintenance", "cover_sub"))
story.append(P("Ohio &middot; Michigan &middot; Pennsylvania", "cover_sub"))
story.append(Spacer(1, 1.6 * inch))
story.append(P("Generated June 2026", "cover_meta"))
story.append(P("Source-of-truth document for Yardmaster outbound campaigns", "cover_meta"))
story.append(P("Prepared by Kinetyca for Yardmaster &amp; Unity Partners", "cover_meta"))
story.append(Spacer(1, 0.4 * inch))
story.append(P("CONFIDENTIAL &mdash; Internal Use Only", "cover_meta"))

story.append(NextPageTemplate("content"))
story.append(PageBreak())


# --- TABLE OF CONTENTS ---
story.append(section_title("Table of Contents"))
story.append(Spacer(1, 0.1 * inch))
toc_rows = [
    ["Section", "Page"],
    ["1.  Client Overview", "3"],
    ["2.  Unique Value Proposition &amp; Positioning", "5"],
    ["3.  Social Proof &amp; Case Studies", "7"],
    ["4.  Target Verticals (Top 5)", "9"],
    ["5.  Ideal Customer Profiles &amp; Personas", "13"],
    ["6.  Pain-to-Value Mapping", "18"],
    ["7.  Signals, Triggers &amp; Timing", "22"],
    ["8.  Cold Email &amp; LinkedIn Messaging Angles", "24"],
    ["9.  AI-Identified Opportunities", "27"],
    ["Appendix &mdash; Data Sources &amp; Gaps", "28"],
]
story.append(make_table(toc_rows, col_widths=[5.3 * inch, 1.0 * inch]))
story.append(Spacer(1, 0.3 * inch))
story.append(P(
    "This playbook synthesizes Unity Partners' market mapping deck (5-13-2026), "
    "the Yardmaster &lt;&gt; Kinetyca onboarding call (2026-05-28), the UVP &amp; Offer "
    "document, the Business Development Assessment, the Top-of-Funnel BRD, and "
    "yardmaster.com. Where sources conflicted, client-confirmed inputs override "
    "AI-derived analysis.",
    "muted",
))
story.append(PageBreak())


# =====================================================================
# SECTION 1 — CLIENT OVERVIEW
# =====================================================================
story.append(section_title("1. Client Overview"))

story.append(subsection("Company snapshot"))
story.append(P(
    "Yardmaster, Inc. is a commercial landscaping and grounds maintenance company "
    "founded in 1971, headquartered in Painesville, Ohio. The business operates from "
    "nine branches across Ohio, Michigan and Pennsylvania, with roughly 500 trained "
    "professionals and 7,500+ commercial properties under recurring service. Yardmaster "
    "is a Unity Partners portfolio company &mdash; this engagement is run jointly with "
    "Unity's deal team."
))
story.append(P(
    "The category is fragmented and relationship-driven. Buyers (commercial property "
    "managers, multifamily owner-operators, REIT facilities leads, corporate real estate "
    "directors, healthcare facilities teams) typically renew or re-bid contracts once a "
    "year. National consolidators (BrightView, Yellowstone) compete on price and scale; "
    "small local operators compete on relationships. Yardmaster's regional scale across "
    "three states with one accountable account manager per property is the structural "
    "wedge."
))

story.append(subsection("Where they sit today"))
overview_rows = [
    ["Metric", "Value"],
    ["2025 revenue", "$46.7M"],
    ["2026 revenue (budget)", "$53.8M (+15% YoY)"],
    ["2027 revenue (Unity target)", "$57.0M"],
    ["Average new-customer deal size", "$24.3K annual"],
    ["Customer LTV", "~$270K (90% retention + 10% annual enhancement &amp; install)"],
    ["Sales cycle", "3&ndash;6 months (prospect Jun&ndash;Sep, propose Q4&ndash;Q1, close Q1&ndash;Q2)"],
    ["Current CAC", "~$2.70 spent per $1 of new revenue (3.5 BDs at $200K each, $1.9M YTD won)"],
    ["Footprint", "9 branches; Ohio (Columbus, Cleveland), Michigan (Detroit), Pennsylvania (Erie)"],
    ["Headcount", "500+ trained professionals"],
    ["Insurance &amp; safety", "$5M general liability; OSHA 30 trained crews"],
    ["Response standard", "Free site assessment within 5 business days"],
    ["Tech stack (in-flight)", "HubSpot (being introduced); Apollo (limited); Aspire (ops); Site Recon"],
]
story.append(make_table(overview_rows, col_widths=[2.6 * inch, 4.1 * inch]))

story.append(Spacer(1, 0.15 * inch))
story.append(subsection("Service lines"))
story.append(P(
    "<b>Core recurring (where annual contracts sit):</b> commercial landscape maintenance, "
    "snow &amp; ice management, irrigation installation &amp; maintenance.",
    "body",
))
story.append(P(
    "<b>Add-on / enhancement (10% of LTV):</b> landscape design &amp; installation, "
    "seasonal color, parking lot &amp; entrance maintenance, facility services (striping, "
    "concrete, painting), athletic fields, tree care, drainage.",
    "body",
))
story.append(P(
    "Commercial maintenance is the entry product for new accounts. Enhancements, "
    "installations and snow are sold into the book post-acquisition. The recurring book "
    "compounds: 90% retention plus an additional 10% from enhancement/install sales each "
    "year is how the $24.3K average deal turns into ~$270K LTV.",
    "body",
))

story.append(subsection("Stakeholders (for this engagement)"))
stakeholder_rows = [
    ["Name", "Role", "Email"],
    ["Joanna Englander", "BD Lead, Yardmaster", "jenglander@yardmaster.com"],
    ["Mike Montenaro", "Yardmaster", "mmontenaro@yardmaster.com"],
    ["Chester Buczynski", "Sister portfolio (Big Lakes Lawncare); coordinating", "chester@biglakeslawncare.com"],
    ["Sounak Banerji", "Unity Partners; engagement lead", "sbanerji@unitypartnerslp.com"],
    ["Grant Van De Casteele", "Unity Partners", "gvandecasteele@unitypartnerslp.com"],
]
story.append(make_table(stakeholder_rows, col_widths=[1.8 * inch, 3.0 * inch, 1.9 * inch]))

story.append(PageBreak())


# =====================================================================
# SECTION 2 — UVP & POSITIONING
# =====================================================================
story.append(section_title("2. Unique Value Proposition &amp; Positioning"))

story.append(subsection("UVP (client&rsquo;s own words)"))
story.append(P(
    "&ldquo;Yardmaster is the only regional commercial grounds partner in the Midwest "
    "that delivers national-scale infrastructure with a named, local account manager "
    "accountable for property performance &mdash; not just mowing.&rdquo;",
    "callout",
))
story.append(P(
    "The 60-second version for cold outreach: &ldquo;We&rsquo;re the only landscape "
    "partner in OH/MI/PA that reports on property performance &mdash; completion rate, "
    "call-back rate, AM touchpoint frequency, budget variance &mdash; not just on whether "
    "the grass got cut. One account manager, one contract, one invoice across maintenance, "
    "snow, irrigation, enhancements and adjacent site work.&rdquo;",
    "body",
))

story.append(subsection("The three differentiators (use these, in this order)"))
story.append(sub3("1.  Regional scale, local accountability"))
story.append(P(
    "Nine branches and 500+ employees across Ohio, Michigan and Pennsylvania &mdash; "
    "but every property gets a named account manager and a five-business-day site "
    "response standard. National consolidators (BrightView, Yellowstone) can&rsquo;t "
    "match the local accountability; sub-regional operators (Five Seasons, "
    "Yardsolutions) can&rsquo;t match the multi-state footprint. This is the wedge "
    "for any prospect with portfolios spanning more than one MSA.",
    "body",
))
story.append(sub3("2.  Property performance reporting &mdash; not landscape deliverables"))
story.append(P(
    "Completion rate, call-back rate, AM touchpoint cadence, budget variance and incident "
    "rate &mdash; tracked, benchmarked and reported monthly. This reframes the BD pitch "
    "from &ldquo;we mow better&rdquo; to &ldquo;here&rsquo;s how we&rsquo;ll keep your "
    "assets performing.&rdquo; Site Recon (property mapping) + Aspire (operations "
    "system) + the Property Performance Review are the proof. Note: this is the "
    "differentiator the client themselves flagged as &ldquo;not fully built today&rdquo; "
    "&mdash; the messaging promises something the ops side needs to keep delivering on.",
    "body",
))
story.append(sub3("3.  One accountable partner across the full site scope"))
story.append(P(
    "Maintenance + enhancements + irrigation + snow + adjacent site work (concrete, "
    "striping, drainage, tree). One contract, one invoice, one phone number. Removes "
    "the property manager&rsquo;s pain of coordinating 3&ndash;5 specialty vendors "
    "and absorbing the finger-pointing when something fails.",
    "body",
))

story.append(subsection("Status quo &mdash; what they do instead of buying"))
story.append(P("Every prospect is currently in one of three states:", "body"))
story.extend(bullets([
    "<b>Incumbent operator</b> &mdash; usually a sub-regional player who&rsquo;s &lsquo;good enough&rsquo; but underperforms; the PM stays because switching feels risky.",
    "<b>National consolidator</b> &mdash; BrightView or Yellowstone for scale and reporting; the PM has lost local accountability and crew continuity, and complaints route through a 1-800 line.",
    "<b>Vendor stack</b> &mdash; self-managing 3&ndash;5 specialty vendors (mow, snow, irrigation, enhancements, tree); the PM&rsquo;s calendar is consumed by vendor management and they take the blame when one vendor&rsquo;s failure shows up on their property.",
]))
story.append(P(
    "The pain that breaks any of these three is: a missed visit during a board tour, "
    "a tenant complaint that escalates, a budget overrun ownership notices, a slip-and-fall "
    "during a winter event, or insurance premium creep after a documented incident.",
    "body",
))

story.append(subsection("Competitive positioning"))
comp_rows = [
    ["Competitor", "How they win", "Where Yardmaster wins"],
    ["BrightView", "National scale, public-company reporting, large national portfolios", "Named local AM; 5-day response; crew continuity; not a 1-800 vendor"],
    ["Yellowstone", "Consolidator pricing, national footprint", "Regional accountability, no out-of-state account oversight"],
    ["EMI", "Aggressive Midwest pricing (willing to cut to 35&ndash;40% gross margin)", "Reporting layer + multi-state coverage; not a one-MSA player"],
    ["Schills", "Regional Midwest, similar size, relationship sales", "Property performance reporting; broader OH/MI/PA footprint"],
    ["Five Seasons", "Sub-regional, strong local relationships", "Scale, systems, multi-state coverage for portfolio owners"],
    ["Yardsolutions", "Local relationships, lower overhead", "Reporting and scale for any portfolio &gt; one MSA"],
]
story.append(make_table(comp_rows, col_widths=[1.3 * inch, 2.6 * inch, 2.8 * inch]))

story.append(Spacer(1, 0.1 * inch))
story.append(subsection("Objections to defuse (from Columbus win/loss patterns)"))
obj_rows = [
    ["Objection", "Defuse"],
    ["&ldquo;You&rsquo;re more expensive than EMI / CLMS.&rdquo;",
     "We price within &plusmn;5% of contracted scope and document budget variance monthly. EMI&rsquo;s lower bid usually shows up as a call-back invoice mid-season."],
    ["&ldquo;Our current vendor knows our property already, switching is painful.&rdquo;",
     "Site Recon maps your full property and gives the new crew the same site knowledge in 5 business days. We&rsquo;ve done this transition for {{N}} properties this year."],
    ["&ldquo;You&rsquo;re a regional player &mdash; can you handle a national portfolio?&rdquo;",
     "We don&rsquo;t pretend to. We cover OH/MI/PA. If you need a single regional anchor in the Midwest plus consistent reporting, that&rsquo;s us. National partners can ride on top of that."],
]
story.append(make_table(obj_rows, col_widths=[2.6 * inch, 4.1 * inch]))

story.append(PageBreak())


# =====================================================================
# SECTION 3 — SOCIAL PROOF & CASE STUDIES
# =====================================================================
story.append(section_title("3. Social Proof &amp; Case Studies"))

story.append(subsection("What we have today"))
story.append(P(
    "Yardmaster&rsquo;s public-facing social proof emphasizes scale and continuity, "
    "not named-customer case studies. The website surfaces:",
    "body",
))
proof_rows = [
    ["Claim", "Detail"],
    ["55+ years operating", "Founded 1971"],
    ["7,500+ properties served", "Across OH/MI/PA"],
    ["3,000+ projects completed", "Maintenance, enhancements, snow, install"],
    ["500+ trained professionals", "9 branches"],
    ["5-day site assessment standard", "Free, documented"],
    ["$5M general liability", "Documented; OSHA 30 trained crews"],
    ["Certifications &amp; affiliations", "NALP, SIMA, ASLA, Ohio Landscapers Assoc., Michigan Nursery &amp; Landscape Assoc., IFMA, SMPS, IREM"],
    ["Existing customer name (confirmed on call)", "CASTO (Columbus property manager, 86 properties)"],
]
story.append(make_table(proof_rows, col_widths=[2.4 * inch, 4.3 * inch]))

story.append(Spacer(1, 0.15 * inch))
story.append(subsection("Gap &mdash; what we need before scaled outbound"))
story.append(P(
    "Cold outreach to 17K+ commercial property decision-makers needs at least one "
    "named-customer case study per target vertical. As of today the brain has only one "
    "explicit customer reference (CASTO) and unattributed website testimonials. To make "
    "the messaging in Sections 8 land, we need:",
    "body",
))
story.extend(bullets([
    "<b>One named multifamily reference</b> (Detroit or Columbus owner-operator) &mdash; properties, total acreage, what changed in completion/call-back rate after switching.",
    "<b>One named industrial / auto OEM reference</b> &mdash; campus size, snow events handled, slip-and-fall incident rate.",
    "<b>One named healthcare reference</b> (Cleveland/Erie) &mdash; campus + MOB scope, response time, infection-control protocol compliance.",
    "<b>One named REIT or institutional investor reference</b> &mdash; portfolio size, multi-state coordination story.",
    "<b>One named commercial PM firm reference</b> &mdash; property count, budget-variance story.",
    "<b>Win/loss anonymized data from Columbus</b> &mdash; the UVP doc references it. Convert two losses into &ldquo;here&rsquo;s what changed&rdquo; learnings for the messaging angles.",
]))
story.append(P(
    "<b>Action for the client:</b> name the 5 reference customers, get verbal approval to use the "
    "logo and one metric in cold outreach. Without these, Section 8 messaging will be "
    "generic to the category.",
    "callout",
))

story.append(subsection("Lead magnets available for outreach"))
story.append(P(
    "Two assets can run as the irresistible offer in cold sequences. Both are low-cost "
    "for Yardmaster, high-perceived-value for a property manager:",
    "body",
))
story.append(sub3("Lead magnet A &mdash; Property Performance Review"))
story.append(P(
    "A 1-page benchmark of the prospect&rsquo;s property (or portfolio) against "
    "Yardmaster&rsquo;s book on five metrics: completion rate, call-back rate, AM "
    "touchpoint frequency, budget variance, incident rate. Produced from public data "
    "+ a 30-minute call with the PM. Delivered as a PDF, no commitment.",
    "body",
))
story.append(sub3("Lead magnet B &mdash; Site Recon Visit"))
story.append(P(
    "Free site visit by a Yardmaster account manager within 5 business days. Output is "
    "a written walk-of-the-property report: drainage issues, turf health, irrigation "
    "status, safety/liability flags, seasonal planning recommendations. This is "
    "Yardmaster&rsquo;s actual onboarding asset &mdash; we&rsquo;re just giving it away "
    "before the contract.",
    "body",
))
story.append(P(
    "Lead magnet A is the right CTA for cold email (low ask, can be sent without a meeting). "
    "Lead magnet B is the right CTA for warmer prospects, LinkedIn replies, and the BD-led "
    "Strategic + Tier 1 outreach.",
    "muted",
))

story.append(PageBreak())


# =====================================================================
# SECTION 4 — TARGET VERTICALS
# =====================================================================
story.append(section_title("4. Target Verticals (Top 5)"))

story.append(P(
    "Verticals are ranked by client-confirmed BD priority + dollar-weighted TAM from "
    "Unity&rsquo;s CoStar market mapping. Total addressable market across the three "
    "MSAs is $278M / 39K properties / 18K decision-making entities. Five percent of "
    "entities (886) control 41% of TAM; that is the phase-1 hunting ground.",
    "body",
))

tam_rows = [
    ["MSA", "TAM", "Properties", "Green Acres", "Avg AC / Property", "Lead theme"],
    ["Detroit", "$114M (41%)", "13,200", "33,400", "2.5", "Auto OEM industrial + suburban multifamily"],
    ["Columbus", "$92M (33%)", "15,511", "26,704", "1.7", "Commercial PMs + multifamily + public sector"],
    ["Cleveland / Erie", "$73M (26%)", "10,188", "20,400", "2.0", "Healthcare systems + regional PMs"],
    ["Total", "$278M", "39K", "80.5K", "&mdash;", "$15,429 / decision-maker average"],
]
story.append(make_table(tam_rows,
    col_widths=[1.2*inch, 0.95*inch, 0.95*inch, 0.95*inch, 1.05*inch, 1.6*inch]))
story.append(Spacer(1, 0.15 * inch))

# Vertical 1
story.append(subsection("Vertical 1 &mdash; Multifamily Owner-Operators  (Confidence: HIGH, client-confirmed)"))
story.append(P(
    "<b>Why now:</b> 5 Detroit multifamily operators alone control ~$25M of TAM "
    "(Sun Communities, YES! Communities, Edward Rose, BEZTAK, Solomon Organization). "
    "Columbus adds Redwood Living, Coastal Ridge, Wallick Communities, Champion, "
    "Borror Properties. Multifamily turnover is the loudest pain &mdash; tenants notice "
    "landscape quality, online reviews mention it, regional managers get pinged when "
    "a property looks neglected during prospect tours."
))
story.append(P(
    "<b>Sweet spot:</b> 5+ properties in one MSA, &gt; 5 AC average per property, "
    "Class A or B garden-style multifamily."
))
story.append(P(
    "<b>Vertical-specific value angle:</b> tenant tour-readiness; consistent crews so "
    "the same property looks the same week-to-week; one regional manager, one AM."
))
story.append(P(
    "<b>Signals &amp; triggers:</b> recent acquisition announcement (CoStar transaction "
    "filing), new community manager hire, RFP posted on real-estate procurement sites, "
    "negative Google review mentioning landscape, regional director job change.",
    "body",
))
story.append(P(
    "<b>Top accounts (from CoStar):</b> Sun Communities (20 props), YES! Communities (15), "
    "Edward Rose &amp; Sons (24), The Solomon Organization (23), BEZTAK (34), "
    "Coastal Ridge Real Estate (43), Ardent Communities (32), Beacon Communities (33), "
    "Redwood Living (37), Cortland (14), GoldOller (10), Monarch Investment (17), "
    "Village Green (44), Oakwood Management (40), KMG Prestige (44), Princeton Management (47).",
    "body",
))

# Vertical 2
story.append(subsection("Vertical 2 &mdash; Commercial Property Management  (Confidence: HIGH)"))
story.append(P(
    "<b>Why now:</b> Largest single category by property count. One CASTO (86 properties) "
    "or Friedman Real Estate (105) becomes a multi-property account on a single contract. "
    "The buyer is the regional property manager &mdash; same job at every firm, same pain "
    "(vendor management), same compensation structure (NOI / tenant satisfaction)."
))
story.append(P(
    "<b>Sweet spot:</b> 15+ properties under management in the target MSA, mixed property "
    "types (office, retail, flex), Class B properties at the higher-margin end."
))
story.append(P(
    "<b>Vertical-specific value angle:</b> &ldquo;Stop being the human switchboard for "
    "five landscape vendors.&rdquo; One contract, one invoice, monthly performance report "
    "the PM can put in front of ownership."
))
story.append(P(
    "<b>Signals &amp; triggers:</b> new portfolio acquisition (CoStar), new property "
    "manager hire (LinkedIn), tenant lease renewal cycle, end-of-Q3 budget planning, "
    "ownership change at a managed asset.",
    "body",
))
story.append(P(
    "<b>Top accounts (from CoStar):</b> Friedman Real Estate (105 props), CASTO (86, existing), "
    "CBRE Group (69), Newmark Group (53), LR Management Services (32), Harbor Group "
    "International (36), McKinley (26), K&amp;D Group (26), Burton Carol (22), Dietz "
    "Property Group (34), Etkin (33), Princeton Management (47), Oakwood Management (40), "
    "Hayman Company (14), DHS Management (19), Drucker + Falk (16).",
    "body",
))

story.append(PageBreak())

# Vertical 3
story.append(subsection("Vertical 3 &mdash; REITs &amp; Institutional Investors  (Confidence: HIGH)"))
story.append(P(
    "<b>Why now:</b> Strategic-tier entities average $740K of TAM each (120x Tier 3). "
    "REITs and institutional investors care less about price and more about reporting, "
    "compliance, and consistency &mdash; which is exactly Yardmaster&rsquo;s positioning. "
    "Decision-making sits with Director of Asset Management or VP of Property "
    "Operations, often outside the MSA."
))
story.append(P(
    "<b>Sweet spot:</b> portfolios &gt; $50M in the target MSAs, multifamily / "
    "industrial / retail exposure, public or private REIT structure."
))
story.append(P(
    "<b>Vertical-specific value angle:</b> documented compliance, budget variance reporting, "
    "incident rate metrics for asset-management dashboards. Translate landscape spend into "
    "NOI and risk metrics the AM team already tracks."
))
story.append(P(
    "<b>Signals &amp; triggers:</b> quarterly earnings call references to NOI / opex "
    "discipline, acquisition announcements in target MSAs, new VP of Asset Management "
    "hire, public investor-day discussion of operating expense management, ESG / "
    "sustainability commitments around water use or pesticide reduction.",
    "body",
))
story.append(P(
    "<b>Top accounts (from CoStar):</b> Sun Communities (20 props strategic), CBRE Group (69), "
    "Newmark Group (53), Realty Income (78), Industrial Realty Group (19), "
    "EQT Real Estate (43), Ashley Capital (28), Link Logistics (30), UMH Properties (11), "
    "RHP Properties (7), Sovereign Partners (8), Green Courte Partners (5).",
    "body",
))

# Vertical 4
story.append(subsection("Vertical 4 &mdash; Corporate Industrial &amp; Auto OEM  (Confidence: HIGH, Detroit-anchored)"))
story.append(P(
    "<b>Why now:</b> Detroit&rsquo;s I-75 / I-94 / I-696 corridors hold 50+ industrial "
    "properties within two miles of each other &mdash; route-density gold. Auto OEMs "
    "are large campus operators with deep facilities teams and clear liability "
    "concerns (slip-and-fall, runoff, perimeter security). Ford, GM and Stellantis "
    "alone account for ~70 properties in the dataset."
))
story.append(P(
    "<b>Sweet spot:</b> 3+ industrial properties &gt; 5 AC each in the target MSA, "
    "manufacturing or logistics SIC codes, in-house facilities team but using "
    "vendor for landscape."
))
story.append(P(
    "<b>Vertical-specific value angle:</b> single regional partner across multiple "
    "plants/distribution centers; documented safety program (OSHA 30, $5M GL); "
    "snow &amp; ice management with the documentation insurance carriers ask for."
))
story.append(P(
    "<b>Signals &amp; triggers:</b> new plant or distribution center opening, "
    "EHS (environmental health &amp; safety) director hire, slip-and-fall lawsuit "
    "in the news, insurance premium increase referenced in 10-K / quarterly filings, "
    "winter weather event coverage in the target MSA.",
    "body",
))
story.append(P(
    "<b>Top accounts (from CoStar):</b> Ford Motor Company (33), General Motors (21), "
    "Stellantis (15), Meijer (45 corp + ind retail), Walmart (55), Kohl&rsquo;s (23), "
    "The Little Tikes Company (6), Abercrombie &amp; Fitch (3), Google (11 industrial sites), "
    "Meta Platforms (4).",
    "body",
))

# Vertical 5
story.append(subsection("Vertical 5 &mdash; Healthcare Systems  (Confidence: MEDIUM-HIGH, Cleveland-anchored)"))
story.append(P(
    "<b>Why now:</b> Cleveland/Erie&rsquo;s $73M TAM is anchored by healthcare. "
    "Cleveland Clinic, University Hospitals, MetroHealth, Trinity Health and Mercy "
    "Health control multi-campus footprints with high reputational stakes. Healthcare "
    "buyers care about patient/visitor experience, infection-control compliance, "
    "and EVS (environmental services) integration."
))
story.append(P(
    "<b>Sweet spot:</b> 2+ campuses in the target MSA, mix of acute care + MOBs + "
    "specialty clinics, EVS or facilities org of 50+ FTEs."
))
story.append(P(
    "<b>Vertical-specific value angle:</b> patient-visible spaces always tour-ready; "
    "documented incident rate and snow response standards for emergency department "
    "access; integration with EVS protocols (no surprises at the loading dock, no "
    "irrigation hitting the air intake)."
))
story.append(P(
    "<b>Signals &amp; triggers:</b> capital expansion announcement (new tower, new MOB), "
    "Joint Commission accreditation cycle, new facilities or EVS director hire, "
    "system M&amp;A (e.g. health system absorbs a community hospital), winter storm "
    "ED-access incident.",
    "body",
))
story.append(P(
    "<b>Top accounts (from CoStar &amp; public data):</b> Cleveland Clinic Foundation, "
    "University Hospitals, MetroHealth System, Trinity Health (Mount Carmel in Columbus, "
    "St. Joseph Mercy in Detroit), Mercy Health, Corewell Health (20 props).",
    "body",
))

story.append(Spacer(1, 0.1 * inch))
story.append(P(
    "<b>Verticals intentionally deprioritized for phase 1:</b> public sector "
    "(complex procurement; Sounak flagged Ohio State, DOD, City of Columbus as low-fit), "
    "education campuses (relationship-led, long cycles), gaming/hospitality (thin in MSA), "
    "data centers (small absolute count). Re-evaluate post phase-1.",
    "muted",
))

story.append(PageBreak())


# =====================================================================
# SECTION 5 — ICPs & PERSONAS
# =====================================================================
story.append(section_title("5. Ideal Customer Profiles &amp; Personas"))

story.append(P(
    "Authority tier framework comes directly from the Top-of-Funnel BRD &mdash; six "
    "decision-makers per company, spanning three authority tiers. Outreach prioritizes "
    "Mid-Management and Senior Leadership tiers; Operational is for referrals and "
    "incumbent-vendor intelligence, not first touch.",
    "body",
))

# Persona group: Multifamily
story.append(subsection("Multifamily Owner-Operator personas"))

story.append(sub3("Persona M-1  &mdash;  VP of Property Operations"))
mp1_rows = [
    ["Field", "Value"],
    ["Department / seniority", "C-suite-adjacent; reports to COO or President"],
    ["Company size", "1,000+ units, 5+ properties, $50M+ portfolio"],
    ["Owns", "Property NOI, tenant satisfaction, vendor performance, capex prioritization"],
    ["Top frustrations", "Inconsistent landscape quality across portfolio; tenant complaints during tours; landscape spend variance that ownership notices"],
    ["Budget authority", "Approves contracts &gt; $50K; signs multi-property MSAs"],
    ["Target when", "Recent acquisition, new community manager hire, public quality complaints, regional director job change"],
    ["Skip when", "Single property owner; lifestyle/hospitality; less than 5 properties"],
]
story.append(make_table(mp1_rows, col_widths=[1.8 * inch, 4.9 * inch]))

story.append(Spacer(1, 0.1 * inch))
story.append(sub3("Persona M-2  &mdash;  Regional Property Manager / Director of Maintenance"))
mp2_rows = [
    ["Field", "Value"],
    ["Department / seniority", "Mid-management; manages 5&ndash;20 properties or one MSA"],
    ["Company size", "Same as M-1, day-to-day operator"],
    ["Owns", "Vendor relationships, day-to-day quality, ground-level escalations, RFP initiation"],
    ["Top frustrations", "Coordinating 3&ndash;5 vendors per property; chasing missed visits; tenant complaints landing in their inbox; documentation absent when ownership asks"],
    ["Budget authority", "Initiates RFPs; sometimes signs property-level contracts &lt; $30K"],
    ["Target when", "New properties added, vendor complaints mentioned in social posts, winter approaching, contract renewal window (typically Sept&ndash;Nov)"],
    ["Skip when", "Self-perform landscape (in-house crews); recent vendor onboarding (&lt; 6 months)"],
]
story.append(make_table(mp2_rows, col_widths=[1.8 * inch, 4.9 * inch]))

story.append(Spacer(1, 0.1 * inch))
story.append(sub3("Persona M-3  &mdash;  Community Manager (on-site)"))
story.append(P(
    "Operational, not budget-authoritative. Don&rsquo;t make this a first-touch persona. "
    "Use them for referrals to the Regional PM and for incumbent-vendor intelligence "
    "(&ldquo;who&rsquo;s your current landscaper, when&rsquo;s the contract up?&rdquo;).",
    "body",
))

story.append(PageBreak())

# Persona group: Commercial PM
story.append(subsection("Commercial Property Management personas"))

story.append(sub3("Persona P-1  &mdash;  VP of Property Management / Director of Property Operations"))
pp1_rows = [
    ["Field", "Value"],
    ["Department / seniority", "Senior leadership at a PM firm or REIT"],
    ["Company size", "15+ properties under management in the target MSA"],
    ["Owns", "Vendor selection across the book, NOI, tenant retention metrics, ownership reporting"],
    ["Top frustrations", "Vendor inconsistency across the portfolio, no single reporting standard, ownership asks &ldquo;why is landscape spend up?&rdquo; mid-year"],
    ["Budget authority", "Signs multi-property MSAs $100K+"],
    ["Target when", "New portfolio acquisition, ownership change at a managed asset, end-of-Q3 budget planning, leadership change in operations"],
    ["Skip when", "Solo asset manager; firm has &lt; 5 properties in target MSA"],
]
story.append(make_table(pp1_rows, col_widths=[1.8 * inch, 4.9 * inch]))

story.append(Spacer(1, 0.1 * inch))
story.append(sub3("Persona P-2  &mdash;  Facilities Manager / Regional Facilities Manager"))
pp2_rows = [
    ["Field", "Value"],
    ["Department / seniority", "Mid-management; reports to P-1"],
    ["Company size", "Same as P-1"],
    ["Owns", "Day-to-day building &amp; site ops, vendor management, tenant escalations, snow ops"],
    ["Top frustrations", "Five different landscape vendors with five different invoices; getting blamed when one fails; no consistent reporting to roll up to ownership"],
    ["Budget authority", "Initiates RFPs; recommends; sometimes signs $25K&ndash;$50K"],
    ["Target when", "Snow season approaching; property visit by ownership scheduled; tenant complaints; new property added to book"],
    ["Skip when", "Single-property facilities role, in-house crews"],
]
story.append(make_table(pp2_rows, col_widths=[1.8 * inch, 4.9 * inch]))

# Persona group: REIT
story.append(subsection("REIT &amp; Institutional Investor personas"))

story.append(sub3("Persona R-1  &mdash;  VP / Director of Asset Management"))
rp1_rows = [
    ["Field", "Value"],
    ["Department / seniority", "Senior leadership; often based outside the target MSA"],
    ["Company size", "$100M+ portfolio across multiple MSAs"],
    ["Owns", "Asset-level NOI, capex planning, opex discipline, ESG reporting"],
    ["Top frustrations", "Inconsistent reporting across markets, no benchmark for landscape opex, surprise capex from deferred maintenance, no answer when investors ask about ESG/water use"],
    ["Budget authority", "Approves regional vendor contracts &gt; $100K; sets reporting standards"],
    ["Target when", "Quarterly earnings discussion of opex discipline, new acquisition in target MSA, new VP of AM hire, ESG report cycle"],
    ["Skip when", "Single-asset investor, pre-stabilization assets"],
]
story.append(make_table(rp1_rows, col_widths=[1.8 * inch, 4.9 * inch]))

story.append(Spacer(1, 0.1 * inch))
story.append(sub3("Persona R-2  &mdash;  Director of Property Operations (in-MSA, REIT/PE-backed PM)"))
story.append(P(
    "The local execution version of R-1. Lives in the MSA, walks properties, signs "
    "the actual contract once R-1 approves the standard. Treat as the &lsquo;buyer&rsquo; "
    "even when R-1 is the &lsquo;decider.&rsquo; Pain set is identical to P-1; "
    "framing should emphasize national-grade reporting at regional pricing.",
    "body",
))

story.append(PageBreak())

# Persona group: Industrial
story.append(subsection("Corporate Industrial / Auto OEM personas"))

story.append(sub3("Persona I-1  &mdash;  Director of Facilities / Director of Corporate Real Estate"))
ip1_rows = [
    ["Field", "Value"],
    ["Department / seniority", "Senior leadership at a Fortune 500 industrial / auto OEM"],
    ["Company size", "3+ industrial sites in the target MSA, &gt; 5 AC each"],
    ["Owns", "Multi-site facilities budget, EHS metrics, capital projects, snow &amp; ice liability"],
    ["Top frustrations", "Slip-and-fall liability documentation; coordinating across plants; no single regional vendor with the right safety program; insurance premium increases after incidents"],
    ["Budget authority", "Approves regional MSAs $250K+"],
    ["Target when", "New plant/DC opening, EHS Director hire, slip-and-fall in the news, winter weather event coverage, insurance renewal cycle"],
    ["Skip when", "Single-site, non-industrial corporate (use I-2 for retail/corporate-campus version)"],
]
story.append(make_table(ip1_rows, col_widths=[1.8 * inch, 4.9 * inch]))

story.append(Spacer(1, 0.1 * inch))
story.append(sub3("Persona I-2  &mdash;  Site Operations Manager / Plant Manager"))
story.append(P(
    "On-site leader at the plant/DC. Has informal vendor approval up to a threshold "
    "(often $25K). Useful as a parallel touch &mdash; if the corporate director moves "
    "slowly, the plant manager can pilot Yardmaster at one site and create internal "
    "evidence. Pain set: keeping the site clean and safe in front of the parent "
    "company&rsquo;s walk-throughs.",
    "body",
))

# Persona group: Healthcare
story.append(subsection("Healthcare System personas"))

story.append(sub3("Persona H-1  &mdash;  VP of Facilities / Director of Plant Operations"))
hp1_rows = [
    ["Field", "Value"],
    ["Department / seniority", "Senior leadership at a hospital system"],
    ["Company size", "2+ campuses in MSA; system-level role"],
    ["Owns", "Facilities &amp; engineering budget, Joint Commission compliance, capital project planning, EVS integration"],
    ["Top frustrations", "Patient-visible spaces, infection-control coordination, snow response for ED access, slip-and-fall liability, EVS &lt;&gt; landscape vendor friction at loading docks"],
    ["Budget authority", "Approves multi-campus contracts $200K+"],
    ["Target when", "Capital expansion announcement (new tower / MOB), Joint Commission accreditation cycle, system M&amp;A, new facilities director hire, winter storm ED-access incident"],
    ["Skip when", "Single MOB, ambulatory-only, no in-system facilities team"],
]
story.append(make_table(hp1_rows, col_widths=[1.8 * inch, 4.9 * inch]))

story.append(Spacer(1, 0.1 * inch))
story.append(sub3("Persona H-2  &mdash;  Director of Environmental Services / EVS Manager"))
story.append(P(
    "Adjacent buyer. Doesn&rsquo;t directly buy landscape, but if grounds and EVS are "
    "fighting at the loading dock, this person is the one complaining. Use as a "
    "secondary touch to validate the &lsquo;one accountable partner&rsquo; angle.",
    "body",
))

story.append(PageBreak())


# =====================================================================
# SECTION 6 — PAIN-TO-VALUE MAPPING
# =====================================================================
story.append(section_title("6. Pain-to-Value Mapping"))
story.append(P(
    "Every pain is taken from either the strategy call (2026-05-28) or the UVP document. "
    "Every value prop maps to a specific Yardmaster capability that exists today or is "
    "in-flight. Outcomes are quantified where the data supports it; placeholders are "
    "marked {{X}} for the operations side to fill before campaign launch.",
    "body",
))

# Multifamily mapping
story.append(subsection("Multifamily Owner-Operators"))
mf_pain_rows = [
    ["Pain", "Value prop", "Outcome (state &rarr; state)"],
    ["Tenant tours arrive and one property looks great, the next looks neglected &mdash; same week, same vendor, different crew.",
     "Same crews returning to the same property each visit. Completion rate tracked monthly.",
     "&ldquo;Did the crew show up?&rdquo; calls per month: {{N}} &rarr; 0. Same-crew rate: <70% &rarr; >95%."],
    ["Regional manager spends 8&ndash;12 hrs/wk coordinating five landscape vendors per property.",
     "One contract, one invoice, one named AM across maintenance + snow + irrigation + enhancements + adjacent site work.",
     "Vendor count per property: 5 &rarr; 1. PM hours/wk on vendor coordination: 8&ndash;12 &rarr; 2."],
    ["Landscape spend variance shows up mid-season; ownership asks why.",
     "Spend within &plusmn;5% of contracted scope; budget variance reported monthly with the line items.",
     "Mid-year spend conversations with ownership: {{N}} &rarr; 0. Budget variance: >15% &rarr; <5%."],
    ["Negative Google reviews mention &ldquo;grounds look bad&rdquo; right before tour season.",
     "Site Recon property mapping + tour-readiness program for known viewing properties.",
     "Tour-period landscape-related complaints: {{N}} &rarr; <2/quarter."],
]
story.append(make_table(mf_pain_rows, col_widths=[2.1 * inch, 2.4 * inch, 2.2 * inch]))

# Commercial PM mapping
story.append(Spacer(1, 0.1 * inch))
story.append(subsection("Commercial Property Management"))
cpm_pain_rows = [
    ["Pain", "Value prop", "Outcome (state &rarr; state)"],
    ["PM is the human switchboard for 5 landscape vendors across the book &mdash; missed visits, finger-pointing, no roll-up reporting.",
     "Single accountable partner across the full site scope; one monthly performance report per property; one quarterly portfolio review.",
     "Vendors managed by the PM: 5 &rarr; 1. Reporting cadence: ad-hoc &rarr; monthly + quarterly."],
    ["Tenant retention conversations include landscape complaints the PM can&rsquo;t put a number on.",
     "Call-back rate and incident rate tracked per property, benchmarked to Yardmaster&rsquo;s book.",
     "Landscape mentions in tenant survey verbatims: anecdotal &rarr; measured. Repeat call-backs per property/yr: {{N}} &rarr; <2."],
    ["Ownership reviews see landscape as an opex line item, not a property-performance metric.",
     "Property Performance Review: completion rate, call-back rate, AM touchpoint frequency, budget variance, incident rate &mdash; the language ownership uses.",
     "Ownership reviews where landscape is the unknown line: {{N}} &rarr; 0."],
    ["Snow season exposes vendor fragility; missed events trigger slip-and-fall risk and emergency invoices.",
     "Pre-season snow plan signed by every PM in October; documented response SLA per property; OSHA 30 trained crews, $5M GL.",
     "Snow-event missed responses: {{N}} &rarr; 0. Slip-and-fall incidents per season: {{N}} &rarr; <{{Target}}."],
]
story.append(make_table(cpm_pain_rows, col_widths=[2.1 * inch, 2.4 * inch, 2.2 * inch]))

story.append(PageBreak())

# REIT mapping
story.append(subsection("REITs &amp; Institutional Investors"))
reit_pain_rows = [
    ["Pain", "Value prop", "Outcome (state &rarr; state)"],
    ["Reporting inconsistency across MSAs &mdash; each market reports landscape differently, can&rsquo;t roll up.",
     "Standard five-metric reporting (completion, call-back, AM touchpoints, variance, incidents) across the OH/MI/PA portfolio.",
     "Markets with standard reporting: 0/N &rarr; N/N for the Yardmaster footprint."],
    ["No benchmark for landscape opex per AC or per door.",
     "Yardmaster book benchmarks delivered with every quarterly review (opex/AC, opex/door, by property type).",
     "Benchmark visibility: none &rarr; quarterly, per-property and per-portfolio."],
    ["Surprise capex from deferred maintenance the previous vendor never flagged.",
     "Site Recon includes deferred-maintenance assessment with multi-year capital plan recommendations.",
     "Deferred-maintenance surprises per year: {{N}} &rarr; 0 (planned and budgeted)."],
    ["Investor questions about water use, pesticide reduction, ESG &mdash; no documented answer.",
     "Irrigation audit + reduced-input program documented per property; water-use deltas reported.",
     "Investor questions with no answer: {{N}} &rarr; 0. Water use reduction: baseline &rarr; {{target%}}."],
]
story.append(make_table(reit_pain_rows, col_widths=[2.1 * inch, 2.4 * inch, 2.2 * inch]))

# Industrial mapping
story.append(Spacer(1, 0.1 * inch))
story.append(subsection("Corporate Industrial &amp; Auto OEM"))
ind_pain_rows = [
    ["Pain", "Value prop", "Outcome (state &rarr; state)"],
    ["Slip-and-fall lawsuits driving insurance premium increases; documentation gaps when carrier asks for snow response records.",
     "OSHA 30 crews, $5M GL, documented per-event snow response log per site, photo evidence, carrier-ready packet.",
     "Documentation gaps in carrier review: {{N}} &rarr; 0. Slip-and-fall incidents/site/yr: {{N}} &rarr; <{{Target}}."],
    ["EHS Director coordinates landscape across {{N}} plants/DCs and {{N}} regional vendors &mdash; no consistency.",
     "One regional partner across all MSA sites; one safety program; one EHS contact; one monthly safety report.",
     "Vendors per region: {{N}} &rarr; 1. Monthly safety report reaches EHS by day-5: 0/mo &rarr; 12/mo."],
    ["Perimeter / runoff / dust-suppression issues surface during EHS audit.",
     "Site Recon audit covers turf health, drainage, irrigation runoff, perimeter buffer.",
     "EHS audit findings related to grounds: {{N}} &rarr; 0."],
    ["New plant opening &mdash; landscape vendor needs to be operational on day 1, the EHS director doesn&rsquo;t know who.",
     "Pre-opening site assessment within 5 business days; documented launch plan; AM assigned before construction completes.",
     "Days from EHS request to first crew on site: {{N}} &rarr; 5 (committed)."],
]
story.append(make_table(ind_pain_rows, col_widths=[2.1 * inch, 2.4 * inch, 2.2 * inch]))

# Healthcare mapping
story.append(Spacer(1, 0.1 * inch))
story.append(subsection("Healthcare Systems"))
hc_pain_rows = [
    ["Pain", "Value prop", "Outcome (state &rarr; state)"],
    ["Patient-visible spaces (entry circle, ED canopy, MOB lobbies) must look hospital-grade; current vendor doesn&rsquo;t prioritize.",
     "Tour-readiness protocol for patient-visible spaces; daily check during peak season; AM-led monthly walk-through.",
     "Patient/visitor complaints about grounds: {{N}} &rarr; <2/qtr."],
    ["Snow event blocks ED access; risk of regulatory citation + patient-care delay.",
     "Pre-season snow plan with documented ED access SLA; OSHA 30 crews on standby; documented response per event.",
     "ED access disruption per snow event: any &rarr; 0. Documented response per event: 0/event &rarr; 1/event."],
    ["EVS and landscape crews collide at loading docks, irrigation hitting air intakes, chemical use not documented.",
     "Site Recon includes EVS coordination; integrated calendar; documented chemical/material list per system protocols.",
     "EVS-landscape coordination incidents: {{N}} &rarr; 0. Chemical use review: ad-hoc &rarr; quarterly with EVS director."],
    ["Joint Commission cycle includes facility/safety walk-through; documentation gaps create findings.",
     "Carrier-ready documentation packet per campus; pre-survey walk-through with facilities director; safety findings tracked.",
     "Joint Commission findings related to grounds/safety: {{N}} &rarr; 0."],
]
story.append(make_table(hc_pain_rows, col_widths=[2.1 * inch, 2.4 * inch, 2.2 * inch]))

story.append(PageBreak())


# =====================================================================
# SECTION 7 — SIGNALS, TRIGGERS, TIMING
# =====================================================================
story.append(section_title("7. Signals, Triggers &amp; Timing"))

story.append(P(
    "Yardmaster&rsquo;s sales cycle is annual. Prospecting is heaviest June&ndash;September, "
    "proposals are written Q4&ndash;Q1, and contracts close late Q1&ndash;early Q2 for "
    "the upcoming season. Triggers below are weighted accordingly &mdash; the highest-value "
    "signals during prospecting season are different from the highest-value signals in "
    "Q4 (proposal season) and Q1 (closing season).",
    "body",
))

story.append(subsection("Tier-1 triggers (act within 5 business days)"))
story.extend(bullets([
    "<b>New acquisition added to portfolio (multifamily / industrial / commercial PM):</b> CoStar transaction record or press release. The PM is figuring out vendor coverage for the new asset; this is the cleanest entry point.",
    "<b>New Facilities / Property Operations / Asset Management leadership hire:</b> LinkedIn job change; new leader is reviewing every vendor in their first 90 days.",
    "<b>RFP posted on real-estate procurement sites or corporate procurement portals:</b> document the existing vendor &amp; the scope; submit Site Recon as the differentiator.",
    "<b>Vendor RFP cycle visible in CoStar or BD intel:</b> 60-90 days before contract expiry. Most multifamily &amp; commercial PM contracts expire Sept&ndash;Dec for the next year.",
    "<b>Slip-and-fall lawsuit or insurance event referenced publicly:</b> news mention, court filing, 10-K language. Insurance risk is the most expensive landscape line item.",
    "<b>Joint Commission survey cycle (healthcare):</b> two months out, facilities directors are inventorying documentation. Bring the carrier-ready packet.",
]))

story.append(subsection("Tier-2 triggers (act this week)"))
story.extend(bullets([
    "<b>Capex / construction announcement:</b> new tower, new MOB, new plant, new distribution center, new Class-A multifamily building. Site needs day-1 landscape coverage.",
    "<b>Quarterly earnings mention of opex discipline or NOI pressure:</b> AM or PM leadership is being measured on this. The Property Performance Review hits the exact metric.",
    "<b>Negative Google/Glassdoor/Yelp mention of grounds:</b> publicly visible quality complaint &mdash; perfect cold-email hook for multifamily.",
    "<b>Snow event coverage in the target MSA:</b> news of slip-and-fall, ED-access disruption, traffic incident on a managed property. Time-bound and emotional.",
    "<b>ESG / sustainability commitment announcement:</b> water use, pesticide reduction, native-plant programs &mdash; tee up the irrigation audit angle.",
    "<b>M&amp;A activity in the prospect&rsquo;s parent company:</b> portfolio review, vendor consolidation conversation almost always follows.",
]))

story.append(subsection("Tier-3 triggers (warm pool / nurture)"))
story.extend(bullets([
    "Recent hiring posts for facilities coordinators, ground supervisors, EHS specialists &mdash; suggests scaling operations.",
    "Tech stack signals: company recently adopted ServiceChannel, Corrigo, or another vendor-management platform &mdash; they&rsquo;re organizing vendors and the door is open.",
    "Recently switched landscape vendor (LinkedIn post by the new vendor) &mdash; revisit in 6 months when the honeymoon ends.",
    "Conference attendance: IFMA, IREM, NMHC, BOMA Detroit/Cleveland/Columbus, SMPS Midwest &mdash; ping for an in-person walkthrough.",
]))

story.append(subsection("Negative signals (do NOT contact)"))
story.extend(bullets([
    "<b>Self-perform operator:</b> in-house grounds crew, no vendor relationship &mdash; landscape vendor RFPs almost never come from these orgs.",
    "<b>Single-property owner with &lt; 2 AC:</b> below Yardmaster&rsquo;s commercial filter; sub-economic.",
    "<b>Recently onboarded with a competitor (&lt; 6 months):</b> honeymoon phase; revisit in 9&ndash;12 months.",
    "<b>Government / public entity that requires open-bid procurement:</b> long sales cycle, low margin; deprioritize for phase-1.",
    "<b>Out-of-region decision-maker with no MSA presence:</b> per BRD, only escalate to national when MSA / state / Midwest are exhausted.",
]))

story.append(PageBreak())


# =====================================================================
# SECTION 8 — MESSAGING ANGLES
# =====================================================================
story.append(section_title("8. Cold Email &amp; LinkedIn Messaging Angles"))

story.append(P(
    "Each vertical gets 2&ndash;3 messaging angles. Subject lines are max 3 words and "
    "lowercase except for company / person names. Body length 50&ndash;80 words. No "
    "em dashes, no exclamation marks. No bracketed placeholders in production copy &mdash; "
    "merge fields are resolved before send.",
    "muted",
))

# Vertical 1
story.append(subsection("Vertical 1 &mdash; Multifamily Owner-Operators"))
story.append(sub3("Angle M-A &mdash; Tour-readiness"))
story.extend(bullets([
    "<b>Hook:</b> tenant tour season + Google reviews mentioning grounds at a specific property",
    "<b>Value lead:</b> tour-ready landscape at every property, every week, same crews",
    "<b>Proof:</b> Yardmaster manages {{X}} multifamily communities in OH/MI/PA; {{Reference}} cut tenant landscape complaints from {{N}} to {{M}} in {{period}}",
    "<b>Problem solved:</b> &ldquo;property looks great this week, looks abandoned next week&rdquo;",
    "<b>Subject direction:</b> &ldquo;{{Property}} tours&rdquo;",
]))

story.append(sub3("Angle M-B &mdash; Vendor fatigue (RPM persona)"))
story.extend(bullets([
    "<b>Hook:</b> regional PM coordinating 5 vendors per property",
    "<b>Value lead:</b> one accountable AM, one invoice, one monthly report across the portfolio",
    "<b>Proof:</b> {{Multifamily reference}} consolidated 5 vendors to 1 across {{X}} properties; PM hours/wk on vendor coordination dropped from 10 to 2",
    "<b>Problem solved:</b> being the human switchboard for vendor escalations",
    "<b>Subject direction:</b> &ldquo;one invoice&rdquo;",
]))

# Vertical 2
story.append(subsection("Vertical 2 &mdash; Commercial Property Management"))
story.append(sub3("Angle P-A &mdash; Performance reporting, not deliverables"))
story.extend(bullets([
    "<b>Hook:</b> ownership review where landscape line items are unexplained",
    "<b>Value lead:</b> monthly Property Performance Review &mdash; completion rate, call-back rate, AM touchpoints, budget variance, incident rate &mdash; the language ownership uses",
    "<b>Proof:</b> {{PM reference}} swapped from a national to Yardmaster; landscape went from unknown line item to quarterly review topic",
    "<b>Problem solved:</b> defending landscape spend mid-year",
    "<b>Subject direction:</b> &ldquo;quarterly variance&rdquo;",
]))

story.append(sub3("Angle P-B &mdash; Snow season liability"))
story.extend(bullets([
    "<b>Hook:</b> approaching snow season + insurance renewal cycle in the prospect&rsquo;s state",
    "<b>Value lead:</b> documented snow response SLA per property, OSHA 30 crews, $5M GL, carrier-ready event packet",
    "<b>Proof:</b> {{Industrial reference}} reduced slip-and-fall incidents from {{N}} to {{M}} across {{X}} sites in one season",
    "<b>Problem solved:</b> the &ldquo;we have no documentation for the carrier&rdquo; conversation",
    "<b>Subject direction:</b> &ldquo;snow documentation&rdquo;",
]))

# Vertical 3
story.append(subsection("Vertical 3 &mdash; REITs &amp; Institutional Investors"))
story.append(sub3("Angle R-A &mdash; Cross-MSA reporting consistency"))
story.extend(bullets([
    "<b>Hook:</b> recent earnings discussion of opex discipline or NOI pressure",
    "<b>Value lead:</b> one reporting standard across the OH/MI/PA footprint &mdash; same 5 metrics, same template, same cadence",
    "<b>Proof:</b> {{REIT reference}} rolled up landscape metrics across {{N}} MSAs for the first time at the {{Q}} board review",
    "<b>Problem solved:</b> &ldquo;every market reports landscape differently&rdquo;",
    "<b>Subject direction:</b> &ldquo;portfolio reporting&rdquo;",
]))

story.append(sub3("Angle R-B &mdash; Deferred maintenance discovery"))
story.extend(bullets([
    "<b>Hook:</b> recently acquired asset in the target MSA",
    "<b>Value lead:</b> Site Recon assessment within 5 business days; deferred-maintenance findings + multi-year capital plan",
    "<b>Proof:</b> on {{X}} recent transitions, Yardmaster identified ${{N}} in deferred work that the prior vendor had not flagged",
    "<b>Problem solved:</b> surprise capex three years into ownership",
    "<b>Subject direction:</b> &ldquo;site recon&rdquo;",
]))

story.append(PageBreak())

# Vertical 4
story.append(subsection("Vertical 4 &mdash; Corporate Industrial &amp; Auto OEM"))
story.append(sub3("Angle I-A &mdash; Carrier-ready documentation"))
story.extend(bullets([
    "<b>Hook:</b> insurance renewal cycle, slip-and-fall in the news, or new EHS director",
    "<b>Value lead:</b> per-event snow response log, photo evidence, OSHA 30 crews, $5M GL &mdash; the packet the carrier asks for",
    "<b>Proof:</b> {{Auto reference}} dropped {{N}} carrier documentation gaps to 0 across {{X}} Detroit-area sites in one season",
    "<b>Problem solved:</b> &ldquo;we have no documentation when the carrier asks&rdquo;",
    "<b>Subject direction:</b> &ldquo;carrier packet&rdquo;",
]))

story.append(sub3("Angle I-B &mdash; New plant / DC opening"))
story.extend(bullets([
    "<b>Hook:</b> press release / job postings indicating new site opening in 6&ndash;12 months",
    "<b>Value lead:</b> pre-opening Site Recon; documented day-1 landscape plan; AM assigned before construction completes",
    "<b>Proof:</b> {{Industrial reference}} went from EHS request to first crew on site in 5 business days for the {{Location}} opening",
    "<b>Problem solved:</b> scrambling for a landscape vendor in the last 30 days of construction",
    "<b>Subject direction:</b> &ldquo;{{Location}} opening&rdquo;",
]))

# Vertical 5
story.append(subsection("Vertical 5 &mdash; Healthcare Systems"))
story.append(sub3("Angle H-A &mdash; ED access &amp; snow response"))
story.extend(bullets([
    "<b>Hook:</b> approaching winter + recent ED-access disruption story in the MSA",
    "<b>Value lead:</b> documented per-event snow response SLA for ED canopies and visitor access; AM-led coordination with EVS",
    "<b>Proof:</b> {{Healthcare reference}} held ED access through every snow event in {{Season}} across {{X}} campuses",
    "<b>Problem solved:</b> ED access disruption + Joint Commission documentation gaps",
    "<b>Subject direction:</b> &ldquo;ED access&rdquo;",
]))

story.append(sub3("Angle H-B &mdash; Patient-visible tour-readiness"))
story.extend(bullets([
    "<b>Hook:</b> Joint Commission survey window approaching, or capital project ribbon-cutting scheduled",
    "<b>Value lead:</b> daily check protocol on patient-visible spaces during peak season; AM-led monthly walk-through with facilities director",
    "<b>Proof:</b> {{Healthcare reference}} reduced patient/visitor complaints about grounds from {{N}} to {{M}} per quarter",
    "<b>Problem solved:</b> entry circle / ED canopy / MOB lobbies looking neglected on tour days",
    "<b>Subject direction:</b> &ldquo;tour readiness&rdquo;",
]))

story.append(Spacer(1, 0.15 * inch))
story.append(subsection("Subject line library (max 3 words, lowercase except names)"))
sl_rows = [
    ["Vertical", "Subject lines"],
    ["Multifamily", "&ldquo;{{Property}} tours&rdquo; &middot; &ldquo;one invoice&rdquo; &middot; &ldquo;tenant complaints&rdquo;"],
    ["Commercial PM", "&ldquo;quarterly variance&rdquo; &middot; &ldquo;snow documentation&rdquo; &middot; &ldquo;{{Firm}} portfolio&rdquo;"],
    ["REITs", "&ldquo;portfolio reporting&rdquo; &middot; &ldquo;site recon&rdquo; &middot; &ldquo;NOI line&rdquo;"],
    ["Industrial", "&ldquo;carrier packet&rdquo; &middot; &ldquo;{{Location}} opening&rdquo; &middot; &ldquo;EHS audit&rdquo;"],
    ["Healthcare", "&ldquo;ED access&rdquo; &middot; &ldquo;tour readiness&rdquo; &middot; &ldquo;survey window&rdquo;"],
]
story.append(make_table(sl_rows, col_widths=[1.5 * inch, 5.2 * inch]))

story.append(PageBreak())


# =====================================================================
# SECTION 9 — AI-IDENTIFIED OPPORTUNITIES
# =====================================================================
story.append(section_title("9. AI-Identified Opportunities"))

story.append(P(
    "Flags raised by the data that the client has <b>not yet confirmed</b>. Treat as "
    "hypotheses for the next strategy call &mdash; not committed strategy.",
    "muted",
))

story.append(subsection("Opportunity A &mdash; Detroit industrial route density as a margin lever"))
story.append(P(
    "Unity&rsquo;s market mapping notes 50+ industrial properties within two miles of "
    "each other along the I-75 corridor. The competitive frame in the UVP document is "
    "&ldquo;regional accountability vs national price.&rdquo; A second frame the client "
    "hasn&rsquo;t explicitly raised: <b>route density &rarr; lower opex &rarr; "
    "competitive pricing</b> on industrial routes specifically. If we can document that "
    "Yardmaster&rsquo;s I-75 / I-94 route density allows margin parity with national "
    "consolidators on industrial portfolios, that flips a real objection (&ldquo;you&rsquo;re "
    "more expensive&rdquo;) into a strength for that one segment.",
    "body",
))

story.append(subsection("Opportunity B &mdash; ESG / water-use audit as a lead magnet"))
story.append(P(
    "REIT and institutional investor disclosures are increasingly asked to include water "
    "use and pesticide/fertilizer reduction. None of the client documents mention an ESG "
    "angle. Yardmaster has the irrigation audit capability today &mdash; packaging it as "
    "&ldquo;ESG-ready landscape audit&rdquo; for REIT prospects gives a low-cost lead magnet "
    "and a public-narrative hook the prospect can take to their investor relations team.",
    "body",
))

story.append(subsection("Opportunity C &mdash; Healthcare focus, not afterthought"))
story.append(P(
    "Cleveland/Erie&rsquo;s $73M TAM is healthcare-anchored, but healthcare ranked fifth "
    "in client priority. With one named healthcare reference, a tighter Joint Commission "
    "/ ED-access narrative, and a packaged &ldquo;hospital-grade grounds&rdquo; SLA, "
    "this could be the highest-margin vertical in the Cleveland MSA. Worth a focused "
    "Q4 push aligned to the Joint Commission survey calendar.",
    "body",
))

story.append(subsection("Opportunity D &mdash; Sister-portfolio cross-sell (Big Lakes Lawncare)"))
story.append(P(
    "Chester Buczynski at Big Lakes Lawncare attended the Yardmaster onboarding call. "
    "Unity has at least two adjacent portfolio companies in landscaping. A coordinated "
    "&ldquo;portfolio play&rdquo; &mdash; targeting Midwest multifamily where Big Lakes "
    "and Yardmaster jointly cover more territory &mdash; could compress the &ldquo;you&rsquo;re "
    "a regional player&rdquo; objection. This is a strategic conversation for Sounak / Unity "
    "more than a tactical campaign decision.",
    "body",
))

story.append(subsection("Opportunity E &mdash; Acquired markets as expansion triggers"))
story.append(P(
    "Chester noted on the call that Yardmaster is acquiring &mdash; if they acquire into a "
    "new market, BDs deploy immediately. The playbook should bake in a routine acquisition-"
    "trigger campaign: 30 days after a market acquisition is announced, every commercial "
    "PM / REIT / industrial entity in that market gets a &ldquo;Yardmaster is now in your "
    "market&rdquo; sequence. Lead magnet A (Property Performance Review) is the right CTA.",
    "body",
))

story.append(PageBreak())


# =====================================================================
# APPENDIX
# =====================================================================
story.append(section_title("Appendix &mdash; Data Sources &amp; Gaps"))

story.append(subsection("Sources used"))
src_rows = [
    ["Source", "Date", "What it gave us"],
    ["Strategy call: Onboarding | Yardmaster &lt;&gt; Kinetyca (60min)",
     "2026-05-28",
     "Sales cycle, Apollo vs EmailBison decision, BD assignment logic, phase-1 / phase-2 split, customization preferences, existing customer mention (CASTO)"],
    ["Scheduling call: Onboarding | Yardmaster &lt;&gt; Kinetyca (12min)",
     "2026-05-26",
     "Stakeholder confirmation, June 4 follow-up scheduled"],
    ["UVP &amp; Offer doc (Yardmaster)",
     "2026-05-27",
     "UVP statement, 3 problems, 3 benefits, status quo framing, competitor list, differentiators, objections"],
    ["Business Dev Assessment Y",
     "2026-05-28",
     "Revenue figures, deal size, LTV, CAC, sales team structure, current tools (Apollo, HubSpot in-flight)"],
    ["Top-of-Funnel BRD (v3)",
     "2026-05-28",
     "MSAs &amp; geo filters, 4-tier segmentation, 6-decision-maker enrichment framework, authority-tier matrix, HubSpot field mapping"],
    ["5-13-2026 Market Mapping Update v1 (Unity Partners)",
     "2026-05-13",
     "$278M TAM, MSA breakdown, top entities, Strategic/Tier 1/Tier 2/Tier 3 segmentation, route-density observation"],
    ["Combine CoStar Data Download (Detroit + CLE + COL)",
     "2026-06-01",
     "Top entities by tier, property counts, green acreage, type classification (REIT, PM, multifamily, corporate, public, healthcare)"],
    ["yardmaster.com",
     "2026-06-03",
     "Services list, 55+ years claim, 7,500+ properties, 3,000+ projects, 500+ employees, certifications (NALP, SIMA, ASLA, etc.)"],
]
story.append(make_table(src_rows, col_widths=[2.6 * inch, 1.1 * inch, 3.0 * inch]))

story.append(Spacer(1, 0.15 * inch))
story.append(subsection("Known gaps &mdash; what we need from the client"))
story.extend(bullets([
    "<b>Named customer references</b> &mdash; at least one per target vertical (multifamily, commercial PM, REIT, industrial, healthcare) with a usable metric.",
    "<b>Win/loss data from Columbus</b> &mdash; referenced in UVP doc but not shared; would sharpen objection handling.",
    "<b>Existing-account list overlay</b> &mdash; the BRD flags this as not yet complete; needed to deduplicate against the 17K Tier 3 list and avoid contacting existing customers cold.",
    "<b>Property Performance Review template</b> &mdash; the UVP doc flags this as &ldquo;not there today.&rdquo; The first cold-email lead magnet depends on having a templated, repeatable deliverable.",
    "<b>Snow event documentation packet</b> &mdash; for the carrier-ready angle in industrial / healthcare verticals.",
    "<b>Pricing &amp; margin guardrails</b> &mdash; how far Yardmaster can flex on price for Strategic / Tier 1 accounts before deal economics break.",
    "<b>Miro GTM board URL</b> &mdash; needed to populate frame-by-frame for visual reference (placeholder until client provides).",
]))

story.append(Spacer(1, 0.15 * inch))
story.append(subsection("Conflicts resolved"))
story.extend(bullets([
    "<b>Apollo vs EmailBison:</b> client started using Apollo. On the strategy call Matteo flagged Apollo&rsquo;s warm-up pool weakness for high-volume cold outbound. Playbook adopts EmailBison for tail volume, Apollo limited to enrichment + cold-call workflows.",
    "<b>Geographic scope:</b> &ldquo;Midwest&rdquo; in early docs; client confirmed on call &mdash; OH/MI/PA only, focus on the 4 MSAs first (Columbus, Cleveland, Detroit, Erie), then state, then Midwest, then national, in that order.",
    "<b>Vertical priority:</b> client flagged multifamily + commercial PM + REIT as top three. Industrial and healthcare flagged here based on TAM share (auto OEM in Detroit, healthcare in Cleveland) even though client didn&rsquo;t rank them as top 3 &mdash; noted in Opportunity C.",
]))

story.append(Spacer(1, 0.2 * inch))
story.append(P(
    "Playbook owner: Kinetyca &middot; Engagement lead: Matteo Fois (matteo@kinetyca.com) "
    "&middot; Client lead: Sounak Banerji, Unity Partners &middot; Yardmaster BD lead: "
    "Joanna Englander",
    "muted",
))


# =====================================================================
# BUILD
# =====================================================================
def main():
    doc = build_doc()
    doc.build(story)
    print(f"Playbook written to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
