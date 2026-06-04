"""
Yardmaster Copy Review PDF.

Renders Template A (Pain-Outcome) and Template B (Signal-Mechanism) from the
Cold Outbound Engagement Framework v1.0 against Yardmaster's playbook for
side-by-side review.

Output: clients/yardmaster/gtm-playbook/Yardmaster_Copy_Review_TemplateA_TemplateB.pdf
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

OUTPUT = Path(__file__).parent / "Yardmaster_Copy_Review_TemplateA_TemplateB.pdf"

# Kinetyca brand palette (sourced from kinetyca.com CSS variables)
KIN_ROSE = HexColor("#812140")     # rose-800-main: primary headers + table headers
KIN_DEEP = HexColor("#54051c")     # rose-900: deepest maroon, cover bands
KIN_MAGENTA = HexColor("#a40047")  # brand magenta: accents, sub-headers
KIN_TINT = HexColor("#f8eaef")     # light rose: table row striping
CODE_BG = HexColor("#fcfbf7")      # warm cream (Kinetyca off-white)
CODE_BORDER = HexColor("#e6e7eb")  # gray-200
INK = HexColor("#222436")          # gunmetal: body text
MUTED = HexColor("#6b7282")        # gray-500: muted text
RULE = HexColor("#e6e7eb")         # gray-200: rules
RED_FLAG = HexColor("#b3122b")     # warning red, distinct from brand rose
PAGE_W, PAGE_H = LETTER
MARGIN = 0.9 * inch
USABLE_W = PAGE_W - 2 * MARGIN

base = getSampleStyleSheet()
styles = {
    "cover_title": ParagraphStyle(
        "cover_title", parent=base["Title"], fontName="Helvetica-Bold",
        fontSize=36, leading=42, textColor=KIN_ROSE, alignment=TA_CENTER,
    ),
    "cover_client": ParagraphStyle(
        "cover_client", parent=base["Title"], fontName="Helvetica-Bold",
        fontSize=46, leading=54, textColor=INK, alignment=TA_CENTER,
    ),
    "cover_sub": ParagraphStyle(
        "cover_sub", parent=base["Normal"], fontName="Helvetica",
        fontSize=14, leading=20, textColor=INK, alignment=TA_CENTER,
    ),
    "cover_meta": ParagraphStyle(
        "cover_meta", parent=base["Normal"], fontName="Helvetica",
        fontSize=10, leading=14, textColor=MUTED, alignment=TA_CENTER,
    ),
    "h1": ParagraphStyle(
        "h1", parent=base["Heading1"], fontName="Helvetica-Bold",
        fontSize=20, leading=24, textColor=KIN_ROSE, spaceBefore=2, spaceAfter=10,
    ),
    "h2": ParagraphStyle(
        "h2", parent=base["Heading2"], fontName="Helvetica-Bold",
        fontSize=13, leading=17, textColor=KIN_ROSE, spaceBefore=10, spaceAfter=4,
    ),
    "h3": ParagraphStyle(
        "h3", parent=base["Heading3"], fontName="Helvetica-Bold",
        fontSize=11, leading=14, textColor=KIN_MAGENTA, spaceBefore=6, spaceAfter=2,
    ),
    "h_subj": ParagraphStyle(
        "h_subj", parent=base["Normal"], fontName="Helvetica-Bold",
        fontSize=10.5, leading=14, textColor=KIN_ROSE, spaceAfter=2,
    ),
    "label": ParagraphStyle(
        "label", parent=base["Normal"], fontName="Helvetica-Bold",
        fontSize=9, leading=12, textColor=MUTED, spaceAfter=2,
    ),
    "body": ParagraphStyle(
        "body", parent=base["Normal"], fontName="Helvetica",
        fontSize=10, leading=14, textColor=INK, spaceAfter=6,
    ),
    "muted": ParagraphStyle(
        "muted", parent=base["Normal"], fontName="Helvetica",
        fontSize=9, leading=12, textColor=MUTED, spaceAfter=4,
    ),
    "code": ParagraphStyle(
        "code", parent=base["Normal"], fontName="Courier",
        fontSize=9.2, leading=13, textColor=INK,
    ),
    "code_label": ParagraphStyle(
        "code_label", parent=base["Normal"], fontName="Courier-Bold",
        fontSize=9.5, leading=14, textColor=KIN_MAGENTA, spaceAfter=2,
    ),
    "bullet": ParagraphStyle(
        "bullet", parent=base["Normal"], fontName="Helvetica",
        fontSize=10, leading=14, textColor=INK, leftIndent=14, bulletIndent=2, spaceAfter=2,
    ),
    "table_cell": ParagraphStyle(
        "table_cell", parent=base["Normal"], fontName="Helvetica",
        fontSize=9, leading=12, textColor=INK,
    ),
    "table_header": ParagraphStyle(
        "table_header", parent=base["Normal"], fontName="Helvetica-Bold",
        fontSize=9.5, leading=12, textColor=white,
    ),
    "flag": ParagraphStyle(
        "flag", parent=base["Normal"], fontName="Helvetica-Bold",
        fontSize=9, leading=12, textColor=RED_FLAG,
    ),
}


def _content(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(MUTED)
    canvas.drawString(MARGIN, 0.5 * inch, "Yardmaster — Copy Review (Template A & B)")
    canvas.drawRightString(PAGE_W - MARGIN, 0.5 * inch, f"Page {doc.page - 1}")
    canvas.drawCentredString(PAGE_W / 2, 0.5 * inch, "CONFIDENTIAL — Internal Review")
    canvas.setStrokeColor(RULE)
    canvas.setLineWidth(0.4)
    canvas.line(MARGIN, 0.7 * inch, PAGE_W - MARGIN, 0.7 * inch)
    canvas.restoreState()


def _cover(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(KIN_DEEP)
    canvas.rect(0, PAGE_H - 1.0 * inch, PAGE_W, 1.0 * inch, fill=1, stroke=0)
    canvas.rect(0, 0, PAGE_W, 0.5 * inch, fill=1, stroke=0)
    canvas.restoreState()


def build_doc():
    doc = BaseDocTemplate(
        str(OUTPUT), pagesize=LETTER,
        leftMargin=MARGIN, rightMargin=MARGIN,
        topMargin=MARGIN, bottomMargin=MARGIN,
        title="Yardmaster Copy Review — Templates A & B",
        author="Kinetyca",
    )
    cover = Frame(MARGIN, MARGIN, USABLE_W, PAGE_H - 2 * MARGIN, id="cover")
    content = Frame(MARGIN, MARGIN, USABLE_W, PAGE_H - 2 * MARGIN, id="content")
    doc.addPageTemplates([
        PageTemplate(id="cover", frames=[cover], onPage=_cover),
        PageTemplate(id="content", frames=[content], onPage=_content),
    ])
    return doc


def P(text, style="body"):
    return Paragraph(text, styles[style])


def bullets(items):
    return [Paragraph(f"&bull;&nbsp; {x}", styles["bullet"]) for x in items]


def code_block(lines):
    """Render an email body in monospace inside a soft box."""
    cells = [[Paragraph(line if line else "&nbsp;", styles["code"])] for line in lines]
    t = Table(cells, colWidths=[USABLE_W - 0.1 * inch])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), CODE_BG),
        ("BOX", (0, 0), (-1, -1), 0.8, CODE_BORDER),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
    ]))
    return t


def make_table(rows, col_widths):
    wrapped = []
    for i, row in enumerate(rows):
        wrapped_row = []
        for cell in row:
            if isinstance(cell, str):
                style = "table_header" if i == 0 else "table_cell"
                wrapped_row.append(Paragraph(cell, styles[style]))
            else:
                wrapped_row.append(cell)
        wrapped.append(wrapped_row)
    t = Table(wrapped, colWidths=col_widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), KIN_ROSE),
        ("TEXTCOLOR", (0, 0), (-1, 0), white),
        ("ALIGN", (0, 0), (-1, -1), "LEFT"),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LINEBELOW", (0, 0), (-1, 0), 0.8, white),
        ("LINEBELOW", (0, 1), (-1, -2), 0.3, RULE),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [white, KIN_TINT]),
    ]))
    return t


def render_email(subject, body_lines, sender_lines, word_count, persona, signal_or_pain):
    """Compose one full rendered-email block."""
    parts = []
    parts.append(P(f"<b>Persona &middot;</b> {persona}", "muted"))
    parts.append(P(f"<b>Hook &middot;</b> {signal_or_pain}", "muted"))
    parts.append(Spacer(1, 0.04 * inch))
    parts.append(P(f"Subject: <b>{subject}</b>", "h_subj"))
    parts.append(Spacer(1, 0.04 * inch))
    parts.append(code_block(body_lines + [""] + sender_lines))
    parts.append(Spacer(1, 0.04 * inch))
    parts.append(P(f"Word count: <b>{word_count}</b>", "muted"))
    return parts


story = []

# ----- COVER -----
story.append(Spacer(1, 1.6 * inch))
story.append(P("Copy Review", "cover_title"))
story.append(Spacer(1, 0.3 * inch))
story.append(P("YARDMASTER", "cover_client"))
story.append(Spacer(1, 0.2 * inch))
story.append(P("Template A (Pain-Outcome) &middot; Template B (Signal-Mechanism)", "cover_sub"))
story.append(P("Rendered for the 5 priority verticals in the GTM Playbook", "cover_sub"))
story.append(Spacer(1, 1.6 * inch))
story.append(P("Generated June 2026", "cover_meta"))
story.append(P("For internal review &mdash; Joanna, Sounak, Chester, Mike", "cover_meta"))
story.append(P("Source: Cold Outbound Engagement Framework v1.0 + Yardmaster GTM Playbook (June 2026)", "cover_meta"))
story.append(Spacer(1, 0.3 * inch))
story.append(P("CONFIDENTIAL &mdash; Internal Review", "cover_meta"))

story.append(NextPageTemplate("content"))
story.append(PageBreak())


# ----- OVERVIEW -----
story.append(P("How to read this document", "h1"))
story.append(P(
    "Two cold-email templates from the Kinetyca Cold Outbound Engagement Framework, "
    "rendered for Yardmaster across the five priority verticals in the GTM Playbook. "
    "Each rendered example shows what the prospect actually receives &mdash; not the "
    "abstract structure. Variables that still need ops or client sign-off appear in "
    "<font face='Courier'>{curly braces}</font>.",
    "body",
))

story.append(P("Which template, when", "h2"))
choice_rows = [
    ["Phase", "Audience", "Recommended template", "Why"],
    ["Phase 1 (BD-led)", "Top 200-890: Strategic + Tier 1/2 (886 entities, 41% of TAM)", "Template B", "CoStar gives us a real per-prospect signal (property count, recent acquisition, MSA exposure). BD sender + named accounts = signal-led wins over generic pain."],
    ["Phase 2 (automated)", "Tier 3 tail (~17,113 entities, $104M TAM)", "Template A", "Volume play. Lower per-lead research budget. 50-80 words, 3 touches over 7 days. Pain + named outcome + concrete CTA."],
]
story.append(make_table(choice_rows, col_widths=[1.1 * inch, 2.0 * inch, 1.3 * inch, 2.3 * inch]))

story.append(Spacer(1, 0.15 * inch))
story.append(P("Style-guide constraints applied to every example", "h2"))
story.extend(bullets([
    "Subject lines: max 3 words, lowercase except company / person names",
    "Email 1 body: 50-80 words for Template A, 70-100 words for Template B",
    "Zero links in body (Email 1 of any sequence)",
    "No em dashes, no exclamation marks, no spam-trigger words (free, click, no cost, money-back, etc.)",
    "No currency symbols and no &lsquo;cost&rsquo; / &lsquo;fee&rsquo; / &lsquo;price&rsquo; vocabulary (per Yardmaster copy rules)",
    "CTA is a concrete deliverable the prospect can answer in one word &mdash; no permission-asks (&ldquo;worth a quick look?&rdquo;, &ldquo;mind if I send?&rdquo; are banned)",
    "Sender title is Director-or-above (Joanna Englander, Mark Stevens, or another VP-level BD lead) &mdash; not AE/SDR",
    "Every email needs a vertical-matched proof point &mdash; flagged in red where the named customer is still TBD",
]))

story.append(PageBreak())


# ===========================================================
# TEMPLATE A
# ===========================================================
story.append(P("Template A &mdash; Pain-Outcome", "h1"))

story.append(P("Structure", "h2"))
story.append(code_block([
    "Hey {FIRST_NAME} - {SPECIFIC_PAIN_FOR_ROLE}.",
    "",
    "We solved this for {VERTICAL_MATCHED_CLIENT}: {ONE_SPECIFIC_OUTCOME_WITH_NUMBER}.",
    "",
    "{CONCRETE_DELIVERABLE_CTA}?",
    "",
    "{SENDER}",
    "Yardmaster",
]))

spec_rows = [
    ["Spec", "Value"],
    ["Word count target", "50-80"],
    ["Sequence depth", "3 touches over 7 days (Email 2 same thread, Email 3 new thread)"],
    ["Sends per variant for kill / winner decisions", "500 / 1000"],
    ["Sender level", "Director or above (BD Lead, VP, Regional Director)"],
    ["Use when (Yardmaster context)", "Phase 2 automated outbound to the Tier 3 tail (~17K entities, avg $6K TAM each)"],
]
story.append(make_table(spec_rows, col_widths=[2.4 * inch, 4.3 * inch]))

story.append(PageBreak())

# ----- TEMPLATE A — Multifamily -----
story.append(P("Template A &middot; Multifamily Owner-Operator", "h2"))
story.extend(render_email(
    subject="tenant complaints",
    persona="Sarah, Regional Property Manager at a 12-property garden-style multifamily operator in Columbus",
    signal_or_pain="Pain: tenant tour-day complaints about grounds when the same crew is at four other properties the same week",
    body_lines=[
        "Hey Sarah - Cedar Pointe is picking up Google reviews mentioning grounds during",
        "tour season, while the same crew is at four other properties the same week.",
        "",
        "We solved this for {Named Multifamily Customer}: same crews returning to the same",
        "site, tenant complaints dropped from 11 to 1 per quarter across {N} communities.",
        "",
        "Want the 1-page benchmark for Cedar Pointe?",
    ],
    sender_lines=[
        "Joanna Englander",
        "VP of Business Development @ Yardmaster",
    ],
    word_count="62",
))

# ----- TEMPLATE A — Commercial PM -----
story.append(Spacer(1, 0.2 * inch))
story.append(P("Template A &middot; Commercial Property Management", "h2"))
story.extend(render_email(
    subject="vendor stack",
    persona="Marcus, Regional Facilities Manager at a mid-market commercial PM firm in Cleveland",
    signal_or_pain="Pain: coordinating 5 vendors per property, 5 invoices, blame routing when one fails",
    body_lines=[
        "Hey Marcus - your team manages grounds across 26 properties with five different",
        "vendors, which means five invoices, five escalation paths, and you absorbing the",
        "blame when one of them misses a visit.",
        "",
        "We solved this for {Named Commercial PM Customer}: one contract across all {N}",
        "properties, vendor coordination dropped from 10 hours per week to 2.",
        "",
        "Want the consolidation plan for your Cleveland book?",
    ],
    sender_lines=[
        "Joanna Englander",
        "VP of Business Development @ Yardmaster",
    ],
    word_count="74",
))

story.append(PageBreak())

# ----- TEMPLATE A — REIT -----
story.append(P("Template A &middot; REIT / Institutional Investor", "h2"))
story.extend(render_email(
    subject="opex line",
    persona="Daniel, VP of Asset Management at a multifamily-focused REIT with assets in Columbus and Detroit",
    signal_or_pain="Pain: landscape opex shows up as an unexplained line item in quarterly reviews",
    body_lines=[
        "Hi Daniel - landscape opex usually shows up in your quarterly review without a",
        "metric attached, which makes it the line ownership questions and nobody can",
        "answer.",
        "",
        "We solved this for {Named REIT Customer}: monthly per-property performance",
        "reporting across {N} markets, landscape moved from question-mark line to one of",
        "their cleanest variance stories.",
        "",
        "Want the reporting sample?",
    ],
    sender_lines=[
        "Joanna Englander",
        "VP of Business Development @ Yardmaster",
    ],
    word_count="65",
))

# ----- TEMPLATE A — Industrial -----
story.append(Spacer(1, 0.2 * inch))
story.append(P("Template A &middot; Corporate Industrial / Auto OEM", "h2"))
story.extend(render_email(
    subject="snow documentation",
    persona="Linda, Director of Facilities at a Tier-1 auto supplier with four plants across the I-75 corridor",
    signal_or_pain="Pain: snow event documentation gaps that surface at insurance renewal",
    body_lines=[
        "Hey Linda - your Detroit plants need snow event documentation that holds up at",
        "carrier renewal, and the current vendor invoice doesn't carry photos, timestamps,",
        "or response logs.",
        "",
        "We solved this for {Named Industrial Customer}: documentation gaps dropped to",
        "zero across {N} sites in one season, first-event response inside 90 minutes.",
        "",
        "Want the audit-ready packet template for one plant?",
    ],
    sender_lines=[
        "Mark Stevens",
        "Regional BD Director @ Yardmaster",
    ],
    word_count="65",
))

story.append(PageBreak())

# ----- TEMPLATE A — Healthcare -----
story.append(P("Template A &middot; Healthcare System", "h2"))
story.extend(render_email(
    subject="ED access",
    persona="Karen, Director of Plant Operations at a 3-campus health system in Cleveland",
    signal_or_pain="Pain: ED access risk during snow events; documentation gaps that surface at Joint Commission",
    body_lines=[
        "Hi Karen - ED access during snow events is the landscape risk that surfaces at",
        "Joint Commission and during the first major storm, with no documentation to show",
        "for the response.",
        "",
        "We solved this for {Named Healthcare Customer}: ED access held through every",
        "snow event last season across {N} campuses, every response logged to the",
        "survey-ready template.",
        "",
        "Want the response-log template for one campus?",
    ],
    sender_lines=[
        "Joanna Englander",
        "VP of Business Development @ Yardmaster",
    ],
    word_count="68",
))

story.append(Spacer(1, 0.2 * inch))
story.append(P("Template A &mdash; observations", "h2"))
story.extend(bullets([
    "Body opens with the role-specific pain in the prospect's own framing &mdash; no agency throat-clearing.",
    "Proof line lands a named customer + a number; no number = no campaign per the framework's vertical-matched proof rule.",
    "CTA is a noun the prospect can say yes to in one word: <i>benchmark, plan, template, sample</i>.",
    "Sender is VP-level, not BD/AE. Two senders (Joanna for OH/MI portfolios, Mark for Detroit industrial) reflect the playbook's geographic BD assignment.",
    "Pain framing is descriptive of the prospect's situation, not category-critiquing (no &ldquo;most companies don't&hellip;&rdquo;).",
]))

story.append(PageBreak())


# ===========================================================
# TEMPLATE B
# ===========================================================
story.append(P("Template B &mdash; Signal-Mechanism", "h1"))

story.append(P("Structure", "h2"))
story.append(code_block([
    "Hi {FIRST_NAME},",
    "",
    "{SPECIFIC_SIGNAL_OBSERVED} - {WHAT_IT_SUGGESTS_ABOUT_THEIR_SITUATION}.",
    "",
    "{PRODUCT/MECHANISM} {DOES_SPECIFIC_THING} for {SIMILAR_COMPANY_TYPE}.",
    "{NAMED_PEER_OUTCOME_WITH_NUMBER}.",
    "",
    "{CONCRETE_DELIVERABLE_CTA}?",
    "",
    "{SENDER}",
    "Yardmaster",
]))

spec_rows_b = [
    ["Spec", "Value"],
    ["Word count target", "70-100"],
    ["Sequence depth", "5 touches over 4-6 weeks (matched to Yardmaster's 3-6 month cycle)"],
    ["Sends per variant for kill / winner decisions", "500 / 1000"],
    ["Sender level", "Director or above"],
    ["Use when (Yardmaster context)", "Phase 1 BD-led outreach to top 200-890 entities &mdash; CoStar gives us a real, per-prospect signal"],
    ["Signal sources (Yardmaster)", "CoStar property count, recent acquisition, MSA route density, new leadership hire, RFP cycle, weather/insurance events"],
]
story.append(make_table(spec_rows_b, col_widths=[2.4 * inch, 4.3 * inch]))

story.append(PageBreak())

# ----- TEMPLATE B — Multifamily -----
story.append(P("Template B &middot; Multifamily Owner-Operator", "h2"))
story.extend(render_email(
    subject="Crestview tours",
    persona="Sarah, VP of Property Operations at a 14-property garden-style multifamily owner in Detroit",
    signal_or_pain="Signal: CoStar shows {Company} added Crestview Apartments to their Detroit portfolio last quarter",
    body_lines=[
        "Hi Sarah,",
        "",
        "Saw {Company} added Crestview Apartments to your Detroit portfolio last quarter -",
        "multi-site multifamily with mixed crews usually means tour-day inconsistency",
        "between properties and tenant complaints that route to the regional director.",
        "",
        "Yardmaster runs same-crew rotations and monthly performance reporting for owner-",
        "operators across OH/MI/PA. {Named Multifamily Customer} cut tour-day complaints",
        "from 11 to 1 per quarter across {N} properties.",
        "",
        "Want the 1-page benchmark for Crestview?",
    ],
    sender_lines=[
        "Joanna Englander",
        "VP of Business Development @ Yardmaster",
    ],
    word_count="85",
))

story.append(PageBreak())

# ----- TEMPLATE B — Commercial PM -----
story.append(P("Template B &middot; Commercial Property Management", "h2"))
story.extend(render_email(
    subject="32-property book",
    persona="Robert, VP of Property Management at a regional PM firm in Cleveland with assets in Cleveland and Columbus",
    signal_or_pain="Signal: CoStar shows 32 commercial properties under management across two MSAs",
    body_lines=[
        "Hi Robert,",
        "",
        "I see your team manages 32 commercial properties across Cleveland and Columbus,",
        "mixed office and retail - at that scale, landscape rolls up as an opex line",
        "ownership questions every quarter without ever having a defensible answer.",
        "",
        "Yardmaster produces a monthly performance report per property (completion rate,",
        "call-back rate, budget variance) that gives the answer before the question gets",
        "asked. {Named Commercial PM Customer} swapped from a national vendor to us",
        "across {N} properties last year.",
        "",
        "Want the portfolio-level reporting sample?",
    ],
    sender_lines=[
        "Joanna Englander",
        "VP of Business Development @ Yardmaster",
    ],
    word_count="93",
))

story.append(PageBreak())

# ----- TEMPLATE B — REIT -----
story.append(P("Template B &middot; REIT / Institutional Investor", "h2"))
story.extend(render_email(
    subject="Columbus add-ons",
    persona="Daniel, VP of Asset Management at a multifamily REIT (Cleveland-based, properties in Columbus and Detroit)",
    signal_or_pain="Signal: CoStar transaction record shows 3 garden-style asset acquisitions in Columbus last quarter",
    body_lines=[
        "Hi Daniel,",
        "",
        "Saw {Company} acquired three garden-style assets in Columbus last quarter,",
        "adding to your existing 14 properties in the metro - landscape opex usually",
        "rolls up differently across MSAs, leaving the asset-management team without a",
        "single reportable line.",
        "",
        "Yardmaster delivers one reporting standard across OH/MI/PA: completion rate,",
        "call-back rate, budget variance, incident rate. {Named REIT Customer} rolled",
        "this up for the first time at their Q3 board review across {N} markets.",
        "",
        "Want to see the format?",
    ],
    sender_lines=[
        "Joanna Englander",
        "VP of Business Development @ Yardmaster",
    ],
    word_count="92",
))

story.append(PageBreak())

# ----- TEMPLATE B — Industrial -----
story.append(P("Template B &middot; Corporate Industrial / Auto OEM", "h2"))
story.extend(render_email(
    subject="I-75 corridor",
    persona="Linda, Director of Facilities at a Tier-1 auto supplier with four plants between Dearborn and Auburn Hills",
    signal_or_pain="Signal: CoStar shows 4 industrial sites within 25 miles along the I-75 corridor &mdash; route density opportunity",
    body_lines=[
        "Hi Linda,",
        "",
        "I see {Company} runs four plants along the I-75 corridor between Dearborn and",
        "Auburn Hills - that route density usually means one regional vendor can cover",
        "all sites with same-day response, but most companies still run four separate",
        "contracts and four sets of invoices.",
        "",
        "Yardmaster routes that corridor weekly with OSHA 30 trained crews and audit-",
        "ready documentation per event. {Named Industrial Customer} consolidated four",
        "contracts into one across {N} sites and cut documentation gaps to zero.",
        "",
        "Want the consolidation map for your sites?",
    ],
    sender_lines=[
        "Mark Stevens",
        "Regional BD Director @ Yardmaster",
    ],
    word_count="93",
))

story.append(PageBreak())

# ----- TEMPLATE B — Healthcare -----
story.append(P("Template B &middot; Healthcare System", "h2"))
story.extend(render_email(
    subject="MetroHealth tower",
    persona="Karen, VP of Facilities at a 3-campus health system in Cleveland (system role, oversees acute + MOBs)",
    signal_or_pain="Signal: capital expansion announcement (new tower / MOB) referenced in recent public filings",
    body_lines=[
        "Hi Karen,",
        "",
        "I saw the new tower at your Beachwood campus opens in Q2 - capital expansions",
        "always surface the same grounds question: who owns ED access in a snow event",
        "across the new and existing campuses, and where the response documentation lives",
        "when Joint Commission asks.",
        "",
        "Yardmaster runs hospital-grade grounds across multi-campus systems with same-",
        "crew rotation and event-by-event response logs. {Named Healthcare Customer}",
        "held ED access through every snow event last season across {N} campuses.",
        "",
        "Want the response-log format?",
    ],
    sender_lines=[
        "Joanna Englander",
        "VP of Business Development @ Yardmaster",
    ],
    word_count="94",
))

story.append(PageBreak())

# ----- TEMPLATE B observations -----
story.append(P("Template B &mdash; observations", "h2"))
story.extend(bullets([
    "Every signal is real and rooted in CoStar data Kinetyca already has &mdash; property count, recent acquisition, route density, MSA exposure. No generic &ldquo;noticed your growth&rdquo; openers.",
    "Mechanism slot describes the work being done <i>for the prospect</i>, not a feature list (per the framework's Client 1 lesson).",
    "Sender continues to be VP-level. The signal does the work the AE-grade sender would otherwise have to do with stronger pain framing.",
    "Subject lines reference the company or property name to lift open rate and pass the &ldquo;not generic&rdquo; sniff test.",
    "CTA stays concrete: <i>benchmark, sample, format, map</i>.",
]))


# ===========================================================
# Gating variables
# ===========================================================
story.append(PageBreak())
story.append(P("Variables that need filling before launch", "h1"))

story.append(P(
    "Every <font face='Courier'>{curly brace}</font> in the rendered examples is a real "
    "blocker. Some are merge fields that resolve at send time from CoStar. Others need "
    "Yardmaster ops or Sounak to confirm before any of these sequences ship.",
    "body",
))

gate_rows = [
    ["Variable", "Source", "Status"],
    ["{First_Name}, {Company}, {Property_Name}", "CoStar + Clay enrichment, resolved at render time", "On track &mdash; Phase 1 enrichment in progress"],
    ["Property count, MSA, route density", "CoStar dataset (Combine_CoStar_Data_Download)", "Available today"],
    ["{Named Multifamily Customer} + outcome metric", "Yardmaster ops &mdash; need 1 named multifamily reference with a usable number", "BLOCKER &mdash; Joanna / Mike to provide"],
    ["{Named Commercial PM Customer} + outcome metric", "Likely CASTO (already named on the call), needs metric attached", "Soft blocker &mdash; metric needed"],
    ["{Named REIT Customer} + outcome metric", "Yardmaster ops &mdash; need 1 institutional / REIT reference", "BLOCKER &mdash; may need pilot to generate"],
    ["{Named Industrial Customer} + outcome metric", "Yardmaster ops &mdash; need 1 Detroit-area industrial reference", "BLOCKER &mdash; may need pilot to generate"],
    ["{Named Healthcare Customer} + outcome metric", "Yardmaster ops &mdash; need 1 healthcare reference", "BLOCKER &mdash; may need pilot to generate"],
    ["{N} (property / campus / site count for proof)", "Comes with the named customer", "Same as above"],
]
story.append(make_table(gate_rows, col_widths=[2.1 * inch, 2.3 * inch, 2.3 * inch]))

story.append(Spacer(1, 0.15 * inch))
story.append(P("Per the framework's Section 3.6 (&ldquo;The case study question&rdquo;), three options when proof isn't there:", "body"))
story.extend(bullets([
    "<b>Option 1 (preferred) &mdash; Scope ICP down to where proof exists.</b> If Yardmaster can name a real Commercial PM reference today (likely CASTO with a number), launch Template B for Commercial PM first. Hold the other four verticals until references land.",
    "<b>Option 2 &mdash; Run a pilot to generate proof.</b> Pick 2-3 friendly prospects per vertical (multifamily, REIT, industrial, healthcare). Run a Property Performance Review on the house. Convert the result to the first case study. Delay broader launch by 4-8 weeks.",
    "<b>Option 3 (last resort) &mdash; Reframe as category authority.</b> &ldquo;We run grounds for property managers, multifamily owners, industrial campuses and health systems across OH/MI/PA&rdquo; with the 7,500 / 3,000 / 500 / 9-branch claims as proof. Default away unless options 1 and 2 are blocked. The framework explicitly says category-authority underperforms.",
]))

story.append(Spacer(1, 0.1 * inch))
story.append(P("Recommendation: pursue Option 1 + Option 2 in parallel. Ship Template B for Commercial PM in Week 1; pilot the other four verticals through Q3 to generate Q4 case studies.", "muted"))


# ===========================================================
# Comparison + recommendation
# ===========================================================
story.append(PageBreak())
story.append(P("Side-by-side &mdash; which template ships first", "h1"))

comp_rows = [
    ["Dimension", "Template A (Pain-Outcome)", "Template B (Signal-Mechanism)"],
    ["Best fit for Yardmaster", "Phase 2 automated outbound to the 17K Tier 3 tail", "Phase 1 BD-led outreach to top 200-890"],
    ["Personalization burden", "Low &mdash; pain is role-keyed, not company-keyed", "Medium &mdash; signal is per-company, sourced from CoStar"],
    ["Word count", "50-80", "70-100"],
    ["Sequence depth", "3 touches over 7 days", "5 touches over 4-6 weeks"],
    ["Subject line shape", "Pain-keyed: &ldquo;vendor stack&rdquo;, &ldquo;ED access&rdquo;, &ldquo;snow documentation&rdquo;", "Company-keyed: &ldquo;Crestview tours&rdquo;, &ldquo;I-75 corridor&rdquo;, &ldquo;32-property book&rdquo;"],
    ["Open rate ceiling", "Medium &mdash; pain language is generic to role", "Higher &mdash; specificity signals real research"],
    ["Reply quality", "Mid &mdash; prospects who self-identify with the pain", "Higher &mdash; prospects who confirm the signal is real"],
    ["Risk if proof slot empty", "Email reads as a category claim &mdash; weakest mode", "Signal still does the work; mechanism still shows competence"],
    ["Volume capability", "Scales to thousands per week per inbox", "~5x lower throughput, higher cost per send"],
    ["When to use both", "Run B for top 200 in Phase 1, A for tail in Phase 2. Different audiences, no overlap, no confusion.", ""],
]
story.append(make_table(comp_rows, col_widths=[1.8 * inch, 2.4 * inch, 2.5 * inch]))

story.append(Spacer(1, 0.15 * inch))
story.append(P("Recommended launch sequence", "h2"))
story.extend(bullets([
    "<b>Week 1 (post case-study unlock):</b> Ship Template B for Commercial PM only. CASTO is named; lock the metric. 200 sends across the top of the list.",
    "<b>Weeks 2-4:</b> Add Template B for one more vertical per week as case studies land. Multifamily &rarr; REIT &rarr; Industrial &rarr; Healthcare.",
    "<b>Weeks 4-6:</b> Stand up the EmailBison infrastructure for Phase 2 (~3 weeks warm-up). Begin Template A rollout to Tier 3 tail starting with multifamily (lowest ACV, highest count).",
    "<b>Week 8+:</b> Both templates running in parallel &mdash; B for the top 890, A for the tail. Weekly review per the framework's Section 4.3 cadence.",
]))

story.append(Spacer(1, 0.2 * inch))
story.append(P(
    "Reviewer asks: Joanna and Sounak to name the customer reference per vertical "
    "and confirm the outcome number per reference. Without those, Template B for "
    "any vertical other than Commercial PM cannot ship.",
    "muted",
))


# Build
def main():
    doc = build_doc()
    doc.build(story)
    print(f"Wrote {OUTPUT}")


if __name__ == "__main__":
    main()
