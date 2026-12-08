"""Generate charts, diagrams, and the 12-slide PowerPoint presentation for Creation of Panchayat Library."""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"
OUTPUT_PPT = BASE_DIR / "Creation_of_Panchayat_Library.pptx"

# Palette
C_BG = RGBColor(0xFA, 0xF7, 0xF2)         # Warm Cream
C_EMERALD = RGBColor(0x1B, 0x43, 0x32)    # Deep Emerald
C_EMERALD_MID = RGBColor(0x2D, 0x6A, 0x4F)
C_EMERALD_SOFT = RGBColor(0xE6, 0xF0, 0xEB)
C_TERRA = RGBColor(0xC8, 0x5A, 0x32)      # Terracotta
C_TERRA_SOFT = RGBColor(0xFB, 0xEE, 0xE9)
C_GOLD = RGBColor(0xD4, 0xA3, 0x73)       # Ochre Gold
C_INK = RGBColor(0x1E, 0x24, 0x21)        # Ink
C_MUTED = RGBColor(0x5A, 0x65, 0x60)      # Muted Slate
C_WHITE = RGBColor(0xFF, 0xFF, 0xFF)
C_BORDER = RGBColor(0xE2, 0xDA, 0xCB)


def generate_collection_chart(out_path: Path):
    """Create a clean horizontal bar chart of initial 500-book collection mix."""
    categories = [
        "Academic & NCERT (Cl. 1-12)",
        "Competitive Exams (KPSC/SSC)",
        "Children & Youth Storybooks",
        "Agriculture & Rural Tech",
        "Regional Literature & Civics",
        "Digital Literacy & Cyber Safety",
    ][::-1]
    counts = [150, 110, 90, 60, 50, 40][::-1]
    colors = ["#1B4332", "#2D6A4F", "#C85A32", "#D4A373", "#40916C", "#74C69D"][::-1]

    fig, ax = plt.subplots(figsize=(6.4, 3.8), dpi=240)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")

    bars = ax.barh(categories, counts, color=colors, height=0.6, edgecolor="none")
    ax.set_xlim(0, 185)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#D8D2C5")
    ax.spines["bottom"].set_color("#D8D2C5")
    ax.tick_params(axis="both", labelsize=9.5, colors="#1E2421")
    ax.set_xlabel("Target Initial Copies (Total = 500 Books)", fontsize=9.5, color="#5A6560", labelpad=8)
    ax.set_title("Balanced Multilingual Collection Mix", fontsize=12, fontweight="bold", color="#1B4332", pad=12, loc="left")

    for bar, cnt in zip(bars, counts):
        pct = round(cnt / 500 * 100)
        ax.text(
            bar.get_width() + 4,
            bar.get_y() + bar.get_height() / 2,
            f"{cnt} ({pct}%)",
            va="center",
            fontsize=9,
            fontweight="bold",
            color="#1E2421",
        )

    plt.tight_layout()
    plt.savefig(out_path, dpi=240)
    plt.close(fig)


def generate_budget_chart(out_path: Path):
    """Create a clean low-cost startup budget breakdown chart."""
    items = [
        "Digital Desk\n(2 PCs + Offline Pack)",
        "Books, Newspapers\n& Periodicals",
        "Shelving Racks,\nTables & Chairs",
        "Signage, Registers\n& Solar LED Backup",
    ][::-1]
    amounts = [18000, 12000, 10000, 5000][::-1]
    colors = ["#1B4332", "#C85A32", "#2D6A4F", "#D4A373"][::-1]

    fig, ax = plt.subplots(figsize=(6.4, 3.8), dpi=240)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")

    bars = ax.barh(items, amounts, color=colors, height=0.56)
    ax.set_xlim(0, 24500)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#D8D2C5")
    ax.spines["bottom"].set_color("#D8D2C5")
    ax.tick_params(axis="both", labelsize=9.5, colors="#1E2421")
    ax.set_xlabel("Estimated One-Time Setup Cost (INR)", fontsize=9.5, color="#5A6560", labelpad=8)
    fig.suptitle("Low-Cost Setup Budget (Total: Rs. 45,000)", fontsize=12, fontweight="bold", color="#1B4332", x=0.54, y=0.96)

    for bar, amt in zip(bars, amounts):
        ax.text(
            bar.get_width() + 450,
            bar.get_y() + bar.get_height() / 2,
            f"Rs. {amt:,}",
            va="center",
            fontsize=9.2,
            fontweight="bold",
            color="#1E2421",
        )

    plt.tight_layout(rect=[0, 0, 1, 0.91])
    plt.savefig(out_path, dpi=240)
    plt.close(fig)


def generate_floorplan_diagram(out_path: Path):
    """Draw a clean 400 sq. ft. Panchayat Library spatial zoning diagram."""
    fig, ax = plt.subplots(figsize=(6.2, 4.0), dpi=240)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FAF7F2")
    ax.set_xlim(0, 20)
    ax.set_ylim(0, 12)
    ax.axis("off")

    # Outer room wall
    outer = patches.FancyBboxPatch((0.4, 0.5), 19.2, 10.6, boxstyle="round,pad=0.15", linewidth=2.5, edgecolor="#1B4332", facecolor="#FAF7F2")
    ax.add_patch(outer)

    zones = [
        (0.9, 6.1, 8.6, 4.5, "#E6F0EB", "#1B4332", "ZONE 1: QUIET READING HALL", "12-Seater Study Tables\nDaylight Windows + LED Lamps"),
        (10.2, 6.1, 8.9, 4.5, "#FBEEE9", "#C85A32", "ZONE 2: BOOK STACKS", "6 Color-Coded Racks (500+ Books)\nAcademic, Agri, Youth & Fiction"),
        (0.9, 1.0, 8.6, 4.4, "#F5EFE4", "#8C5A2B", "ZONE 3: DIGITAL LEARNING DESK", "2 Refurbished Desktops + Printer\nOffline DIKSHA & E-Seva Portal"),
        (10.2, 1.0, 8.9, 4.4, "#E9F2EE", "#2D6A4F", "ZONE 4: HELPDESK & NOTICE WALL", "Issue/Return Counter + Member Cards\nJob Alerts, Weather & Gram Sabha Info"),
    ]

    for x, y, w, h, fc, ec, title, desc in zones:
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.15", linewidth=1.6, edgecolor=ec, facecolor=fc)
        ax.add_patch(rect)
        ax.text(x + w / 2, y + h - 0.9, title, ha="center", va="center", fontsize=9.2, fontweight="bold", color=ec)
        ax.text(x + w / 2, y + h / 2 - 0.45, desc, ha="center", va="center", fontsize=8.3, color="#1E2421", linespacing=1.45)

    ax.text(10, 11.55, "400 Sq. Ft. Panchayat Room Layout (20 ft x 20 ft)", ha="center", va="center", fontsize=11, fontweight="bold", color="#1B4332")
    plt.tight_layout()
    plt.savefig(out_path, dpi=240)
    plt.close(fig)


def set_slide_bg(slide, color: RGBColor):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_header(slide, eyebrow: str, title: str, speaker_badge: str):
    # Top thin accent line
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.08))
    bar.fill.solid()
    bar.fill.fore_color.rgb = C_EMERALD
    bar.line.fill.background()

    # Eyebrow
    tb_eye = slide.shapes.add_textbox(Inches(0.65), Inches(0.28), Inches(8.5), Inches(0.32))
    tf_eye = tb_eye.text_frame
    tf_eye.word_wrap = True
    tf_eye.margin_left = tf_eye.margin_top = 0
    p = tf_eye.paragraphs[0]
    p.text = eyebrow.upper()
    p.font.name = "Calibri"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = C_TERRA

    # Speaker pill top right
    pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(9.55), Inches(0.28), Inches(3.15), Inches(0.36))
    pill.fill.solid()
    pill.fill.fore_color.rgb = C_EMERALD_SOFT
    pill.line.color.rgb = C_EMERALD_MID
    pill.line.width = Pt(0.75)
    tf_p = pill.text_frame
    tf_p.margin_left = tf_p.margin_right = Inches(0.08)
    tf_p.margin_top = tf_p.margin_bottom = 0
    tf_p.vertical_anchor = MSO_ANCHOR.MIDDLE
    pp = tf_p.paragraphs[0]
    pp.alignment = PP_ALIGN.CENTER
    pp.text = speaker_badge
    pp.font.name = "Calibri"
    pp.font.size = Pt(10.5)
    pp.font.bold = True
    pp.font.color.rgb = C_EMERALD

    # Title
    tb_title = slide.shapes.add_textbox(Inches(0.65), Inches(0.58), Inches(12.0), Inches(0.62))
    tf_t = tb_title.text_frame
    tf_t.word_wrap = True
    tf_t.margin_left = tf_t.margin_top = 0
    pt = tf_t.paragraphs[0]
    pt.text = title
    pt.font.name = "Georgia"
    pt.font.size = Pt(25)
    pt.font.bold = True
    pt.font.color.rgb = C_EMERALD

    # Divider line
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.65), Inches(1.24), Inches(12.03), Inches(0.02))
    line.fill.solid()
    line.fill.fore_color.rgb = C_BORDER
    line.line.fill.background()


def add_footer(slide, slide_num: int):
    tb = slide.shapes.add_textbox(Inches(0.65), Inches(7.08), Inches(10.5), Inches(0.3))
    tf = tb.text_frame
    tf.margin_left = tf.margin_top = 0
    p = tf.paragraphs[0]
    p.text = "Community Project: Creation of Panchayat Library  |  Gram Pustakalaya"
    p.font.name = "Calibri"
    p.font.size = Pt(10)
    p.font.color.rgb = C_MUTED

    tb_n = slide.shapes.add_textbox(Inches(11.6), Inches(7.08), Inches(1.08), Inches(0.3))
    tf_n = tb_n.text_frame
    tf_n.margin_left = tf_n.margin_top = 0
    pn = tf_n.paragraphs[0]
    pn.alignment = PP_ALIGN.RIGHT
    pn.text = f"{slide_num} / 12"
    pn.font.name = "Calibri"
    pn.font.size = Pt(10)
    pn.font.bold = True
    pn.font.color.rgb = C_EMERALD


def add_card(slide, left, top, width, height, title, bullets, accent=C_EMERALD, bg=C_WHITE):
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    box.fill.solid()
    box.fill.fore_color.rgb = bg
    box.line.color.rgb = C_BORDER
    box.line.width = Pt(1)

    # Top accent stripe inside card
    stripe = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(0.08))
    stripe.fill.solid()
    stripe.fill.fore_color.rgb = accent
    stripe.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(left + 0.22), Inches(top + 0.2), Inches(width - 0.44), Inches(height - 0.32))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0

    p0 = tf.paragraphs[0]
    p0.text = title
    p0.font.name = "Georgia"
    p0.font.size = Pt(15)
    p0.font.bold = True
    p0.font.color.rgb = accent
    p0.space_after = Pt(8)

    for b in bullets:
        p = tf.add_paragraph()
        p.text = f"•  {b}"
        p.font.name = "Calibri"
        p.font.size = Pt(12.5)
        p.font.color.rgb = C_INK
        p.space_after = Pt(5)


def set_notes(slide, text: str):
    notes = slide.notes_slide
    notes.notes_text_frame.text = text


def build_presentation():
    collection_chart = ASSETS_DIR / "collection_chart.png"
    budget_chart = ASSETS_DIR / "budget_chart.png"
    floorplan_img = ASSETS_DIR / "floorplan_diagram.png"
    hero_img = ASSETS_DIR / "hero-library.jpg"
    community_img = ASSETS_DIR / "community-reading.jpg"

    generate_collection_chart(collection_chart)
    generate_budget_chart(budget_chart)
    generate_floorplan_diagram(floorplan_img)

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # ---------------- SLIDE 1: TITLE SLIDE ----------------
    s1 = prs.slides.add_slide(blank)
    set_slide_bg(s1, C_EMERALD)

    # Right hero illustration framed cleanly
    if hero_img.exists():
        frame = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.15), Inches(1.05), Inches(5.55), Inches(4.55))
        frame.fill.solid()
        frame.fill.fore_color.rgb = C_BG
        frame.line.color.rgb = C_GOLD
        frame.line.width = Pt(2)
        s1.shapes.add_picture(str(hero_img), Inches(7.3), Inches(1.2), width=Inches(5.25))

    # Pill
    p_box = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.75), Inches(0.95), Inches(3.2), Inches(0.4))
    p_box.fill.solid()
    p_box.fill.fore_color.rgb = C_TERRA
    p_box.line.fill.background()
    tf_pb = p_box.text_frame
    tf_pb.vertical_anchor = MSO_ANCHOR.MIDDLE
    pp = tf_pb.paragraphs[0]
    pp.alignment = PP_ALIGN.CENTER
    pp.text = "COMMUNITY PROJECT PRESENTATION"
    pp.font.name = "Calibri"
    pp.font.size = Pt(11)
    pp.font.bold = True
    pp.font.color.rgb = C_WHITE

    # Title
    tb1 = s1.shapes.add_textbox(Inches(0.75), Inches(1.6), Inches(6.1), Inches(2.5))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    tf1.margin_left = tf1.margin_top = 0
    pt1 = tf1.paragraphs[0]
    pt1.text = "Creation of\nPanchayat Library"
    pt1.font.name = "Georgia"
    pt1.font.size = Pt(40)
    pt1.font.bold = True
    pt1.font.color.rgb = C_WHITE
    pt1.space_after = Pt(14)

    ps1 = tf1.add_paragraph()
    ps1.text = "Gram Pustakalaya: Empowering Rural Communities Through Accessible Books, Quiet Study Spaces & Digital Literacy"
    ps1.font.name = "Calibri"
    ps1.font.size = Pt(15.5)
    ps1.font.color.rgb = RGBColor(0xD8, 0xE6, 0xDF)

    # Team strip at bottom
    team_panel = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.75), Inches(5.9), Inches(11.95), Inches(1.05))
    team_panel.fill.solid()
    team_panel.fill.fore_color.rgb = RGBColor(0x13, 0x31, 0x24)
    team_panel.line.color.rgb = C_GOLD
    team_panel.line.width = Pt(1)

    members = [
        ("Anmol", "1MV25IC007"),
        ("Harshit", "1MV25IC022"),
        ("Aayush Raj Pandey", "1MV25IC001"),
        ("Nayan Sharma", "1MV25IC035"),
    ]
    for idx, (m_name, m_usn) in enumerate(members):
        x = 0.95 + idx * 2.95
        mtb = s1.shapes.add_textbox(Inches(x), Inches(6.05), Inches(2.75), Inches(0.75))
        mtf = mtb.text_frame
        mtf.margin_left = mtf.margin_top = 0
        mp1 = mtf.paragraphs[0]
        mp1.text = m_name
        mp1.font.name = "Georgia"
        mp1.font.size = Pt(14)
        mp1.font.bold = True
        mp1.font.color.rgb = C_WHITE
        mp2 = mtf.add_paragraph()
        mp2.text = m_usn
        mp2.font.name = "Consolas"
        mp2.font.size = Pt(11.5)
        mp2.font.color.rgb = C_GOLD

    set_notes(s1, "Speaker: Anmol (1MV25IC007). Welcome faculty, evaluators, and peers. Introduce the topic 'Creation of Panchayat Library' and introduce all four team members with their USNs.")

    # ---------------- SLIDE 2: INTRODUCTION & VISION ----------------
    s2 = prs.slides.add_slide(blank)
    set_slide_bg(s2, C_BG)
    add_header(s2, "01 • Context & Vision", "Why a Panchayat Library Matters Today", "Speaker: Anmol (1MV25IC007)")
    add_footer(s2, 2)

    add_card(
        s2, 0.65, 1.55, 5.85, 2.55,
        "Our Core Vision — Gram Pustakalaya",
        [
            "Transform underutilized Gram Panchayat spaces into vibrant, free community learning centers.",
            "Ensure every student, youth aspirant, farmer, and homemaker has equal access to knowledge.",
            "Combine physical multilingual books with guided digital literacy under one roof."
        ],
        accent=C_EMERALD
    )
    add_card(
        s2, 0.65, 4.3, 5.85, 2.45,
        "Alignment With National Rural Goals",
        [
            "Supports National Education Policy (NEP 2020) foundational literacy & lifelong learning.",
            "Complements Digital India & PMGDISHA by providing local hands-on computer access.",
            "Strengthens Gram Swaraj by hosting transparent civic & welfare scheme information."
        ],
        accent=C_TERRA
    )

    # Right 4-pillar visual boxes
    pillars = [
        ("Students (Cl. 1–12)", "Quiet study space, NCERT reference guides & science kits for board prep."),
        ("Rural Youth", "Daily newspapers, competitive exam books (KPSC/SSC) & peer study groups."),
        ("Farmers & SHGs", "Crop advisory, soil health guides, mandi rates & welfare scheme awareness."),
        ("Women & Seniors", "Regional literature, health literacy & safe digital banking workshops."),
    ]
    for i, (ptitle, pdesc) in enumerate(pillars):
        row = i // 2
        col = i % 2
        px = 6.8 + col * 3.0
        py = 1.55 + row * 2.65
        add_card(s2, px, py, 2.85, 2.45, ptitle, [pdesc], accent=C_EMERALD_MID if i % 2 == 0 else C_GOLD, bg=C_WHITE)

    set_notes(s2, "Speaker: Anmol (1MV25IC007). Explain why rural libraries are vital civic infrastructure and how all four community segments benefit.")

    # ---------------- SLIDE 3: PROBLEM STATEMENT & NEEDS ----------------
    s3 = prs.slides.add_slide(blank)
    set_slide_bg(s3, C_BG)
    add_header(s3, "02 • Problem Statement", "Key Knowledge & Infrastructure Gaps Identified", "Speaker: Anmol (1MV25IC007)")
    add_footer(s3, 3)

    problems = [
        ("1. Lack of Study Spaces", "Many rural households lack quiet, well-lit rooms for focused evening and exam preparation."),
        ("2. Costly Reference Books", "Competitive exam manuals, NCERT guides, and storybooks are expensive and unavailable locally."),
        ("3. Rural Digital Divide", "Students and villagers struggle with online scholarship forms, e-KYC, and cyber-fraud risks."),
        ("4. Fragmented Civic Info", "Farmers and SHGs miss government subsidies due to lack of simplified, localized guidance."),
    ]
    for i, (t, d) in enumerate(problems):
        col = i % 2
        row = i // 2
        add_card(s3, 0.65 + col * 6.1, 1.55 + row * 2.1, 5.9, 1.9, t, [d], accent=C_TERRA)

    # Bottom Insight Banner
    banner = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.65), Inches(5.8), Inches(12.0), Inches(1.0))
    banner.fill.solid()
    banner.fill.fore_color.rgb = C_EMERALD_SOFT
    banner.line.color.rgb = C_EMERALD_MID
    btf = banner.text_frame
    btf.word_wrap = True
    btf.vertical_anchor = MSO_ANCHOR.MIDDLE
    bp = btf.paragraphs[0]
    bp.text = "Key Takeaway: A single Panchayat Library with ~500 curated books and 2 digital workstations directly bridges all four gaps at a fraction of urban coaching or library costs."
    bp.font.name = "Calibri"
    bp.font.size = Pt(14)
    bp.font.bold = True
    bp.font.color.rgb = C_EMERALD

    set_notes(s3, "Speaker: Anmol (1MV25IC007). Walk through the four gaps observed in rural communities and transition smoothly to Harshit for Objectives.")

    # ---------------- SLIDE 4: PROJECT OBJECTIVES ----------------
    s4 = prs.slides.add_slide(blank)
    set_slide_bg(s4, C_BG)
    add_header(s4, "03 • Project Objectives", "Measurable Goals for Our Panchayat Library Model", "Speaker: Harshit (1MV25IC022)")
    add_footer(s4, 4)

    add_card(
        s4, 0.65, 1.55, 5.85, 5.15,
        "Short-Term Objectives (0–3 Months)",
        [
            "Establish a dedicated 400 sq. ft. reading room inside the Gram Panchayat Bhavan.",
            "Build an initial collection of 500+ books via community book drives & Panchayat support.",
            "Enroll 150+ village members using free, zero-deposit Library Membership Cards.",
            "Deploy our working Panchayat Library Web Portal for book search and circulation tracking.",
            "Launch weekly children's reading hours and youth competitive exam study circles."
        ],
        accent=C_EMERALD
    )
    add_card(
        s4, 6.8, 1.55, 5.85, 5.15,
        "Long-Term Objectives (6–24 Months)",
        [
            "Grow collection to 1,500+ multilingual titles covering school, career, and agriculture.",
            "Operate a self-sustaining Digital Seva Desk for scholarships, UPI safety & farmer portals.",
            "Train local youth volunteers as peer librarians to ensure zero-dependency continuity.",
            "Improve measurable school reading fluency and local competitive exam participation.",
            "Create a replicable blueprint adoptable by neighboring Gram Panchayats."
        ],
        accent=C_TERRA
    )

    set_notes(s4, "Speaker: Harshit (1MV25IC022). Present both immediate launch goals and long-term sustainability objectives.")

    # ---------------- SLIDE 5: SPACE & INFRASTRUCTURE ----------------
    s5 = prs.slides.add_slide(blank)
    set_slide_bg(s5, C_BG)
    add_header(s5, "04 • Space & Infrastructure", "400 Sq. Ft. Smart Zoning & Low-Cost Setup", "Speaker: Harshit (1MV25IC022)")
    add_footer(s5, 5)

    # Floorplan image on left
    fp_box = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.65), Inches(1.55), Inches(6.7), Inches(5.15))
    fp_box.fill.solid()
    fp_box.fill.fore_color.rgb = C_WHITE
    fp_box.line.color.rgb = C_BORDER
    s5.shapes.add_picture(str(floorplan_img), Inches(0.8), Inches(1.85), width=Inches(6.4))

    add_card(
        s5, 7.6, 1.55, 5.05, 2.5,
        "Ergonomic & Inclusive Design",
        [
            "Natural ventilation, bright LED lighting, and solar inverter backup for evening study.",
            "Separate quiet reading tables and children's floor-mat reading nook.",
            "Wheelchair-accessible ground-floor entry inside Panchayat premises."
        ],
        accent=C_EMERALD
    )
    add_card(
        s5, 7.6, 4.25, 5.05, 2.45,
        "Smart Digital & Low-Cost Gear",
        [
            "2 refurbished desktops preloaded with offline NCERT/DIKSHA video packs.",
            "Color-coded steel racks & laminated shelf labels for effortless browsing.",
            "Dedicated Community Notice Wall for exam dates, weather & Panchayat notices."
        ],
        accent=C_TERRA
    )

    set_notes(s5, "Speaker: Harshit (1MV25IC022). Explain the 4-zone room layout diagram and emphasize how an existing Panchayat room is repurposed economically.")

    # ---------------- SLIDE 6: COLLECTION STRATEGY ----------------
    s6 = prs.slides.add_slide(blank)
    set_slide_bg(s6, C_BG)
    add_header(s6, "05 • Resource Curation", "Multilingual Collection Strategy & Book Drives", "Speaker: Harshit (1MV25IC022)")
    add_footer(s6, 6)

    chart_box = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.65), Inches(1.55), Inches(6.9), Inches(5.15))
    chart_box.fill.solid()
    chart_box.fill.fore_color.rgb = C_WHITE
    chart_box.line.color.rgb = C_BORDER
    s6.shapes.add_picture(str(collection_chart), Inches(0.8), Inches(1.95), width=Inches(6.6))

    add_card(
        s6, 7.8, 1.55, 4.85, 2.45,
        "Three-Language Priority",
        [
            "Regional Language (Kannada) for broad community & farmer accessibility.",
            "Hindi & English for NCERT school curricula, science, and national exams.",
            "Daily newspapers & monthly employment/agriculture magazines."
        ],
        accent=C_EMERALD
    )
    add_card(
        s6, 7.8, 4.2, 4.85, 2.5,
        "Sourcing Without Heavy Spend",
        [
            "Campus & Alumni Book Donation Drives ('Donate 1 Book, Empower 10 Readers').",
            "Free NCERT / DIKSHA / NBT subsidized rural library bundles.",
            "Transparent digital cataloging with unique Book IDs (e.g., BK-101)."
        ],
        accent=C_TERRA
    )

    set_notes(s6, "Speaker: Harshit (1MV25IC022). Walk through the 500-book collection mix chart and hand over to Aayush Raj Pandey for the Website & Digital Portal demo.")

    # ---------------- SLIDE 7: WORKING WEBSITE SHOWCASE ----------------
    s7 = prs.slides.add_slide(blank)
    set_slide_bg(s7, C_BG)
    add_header(s7, "06 • Working Digital Portal", "Gram Pustakalaya Web Application (Live Prototype)", "Speaker: Aayush Raj Pandey (1MV25IC001)")
    add_footer(s7, 7)

    features = [
        ("Smart Book Catalog", "Real-time search by title or author, filter by 6 categories & 3 languages, and check copy availability instantly."),
        ("One-Click Issue & Return", "Digital circulation workflow tracks borrower Member ID, 14-day due dates, and updates shelf counts automatically."),
        ("Instant Digital Library Card", "30-second villager registration generates a unique GP-2026-XXX pass preview persisted in browser storage."),
        ("Book Donation & Events Hub", "Community donors log book contributions live; residents RSVP to weekly storytelling, exam & Kisan clinics."),
        ("Offline-Ready E-Learning", "Built-in field guides for DIKSHA, competitive exam study plans, UPI cyber-safety, and Kisan portals."),
        ("Zero-Server Portability", "Pure HTML5/CSS3/JS architecture runs directly on any library PC or Panchayat browser without cloud costs."),
    ]
    for i, (ft, fd) in enumerate(features):
        col = i % 3
        row = i // 3
        add_card(s7, 0.65 + col * 4.1, 1.55 + row * 2.6, 3.85, 2.38, ft, [fd], accent=C_EMERALD if i % 2 == 0 else C_TERRA)

    set_notes(s7, "Speaker: Aayush Raj Pandey (1MV25IC001). Present the working website built for this project — highlight catalog search, book issue/return, instant membership card, and offline-friendly guides.")

    # ---------------- SLIDE 8: IMPLEMENTATION ROADMAP ----------------
    s8 = prs.slides.add_slide(blank)
    set_slide_bg(s8, C_BG)
    add_header(s8, "07 • Execution Methodology", "4-Phase Implementation Roadmap", "Speaker: Aayush Raj Pandey (1MV25IC001)")
    add_footer(s8, 8)

    phases = [
        ("Phase 1 • Weeks 1–2", "Survey & Panchayat MoU", [
            "Conduct door-to-door village reading needs survey.",
            "Secure 400 sq. ft. room approval from Gram Panchayat.",
            "Form a 5-member Village Library Committee."
        ], C_EMERALD),
        ("Phase 2 • Weeks 3–4", "Space Setup & Book Drive", [
            "Clean, paint, and install shelves, lighting & seating.",
            "Run college & alumni book collection drives.",
            "Sort and stamp 500+ books across 6 racks."
        ], C_TERRA),
        ("Phase 3 • Weeks 5–6", "Digital Desk & Portal", [
            "Install 2 desktops + offline NCERT/DIKSHA packs.",
            "Deploy Gram Pustakalaya web portal for circulation.",
            "Train 2 local youth volunteers on cataloging."
        ], C_EMERALD_MID),
        ("Phase 4 • Week 7+", "Launch & Weekly Rhythm", [
            "Inaugurate library during Gram Sabha gathering.",
            "Issue free membership cards to first 150 residents.",
            "Start weekly reading, exam & digital clinics."
        ], C_GOLD),
    ]
    for i, (p_tag, p_title, p_bullets, p_col) in enumerate(phases):
        x = 0.65 + i * 3.08
        add_card(s8, x, 1.65, 2.88, 4.95, f"{p_tag}\n{p_title}", p_bullets, accent=p_col)

    set_notes(s8, "Speaker: Aayush Raj Pandey (1MV25IC001). Walk left-to-right across the 4 implementation phases from village survey to launch.")

    # ---------------- SLIDE 9: BUDGET & SUSTAINABILITY ----------------
    s9 = prs.slides.add_slide(blank)
    set_slide_bg(s9, C_BG)
    add_header(s9, "08 • Budget & Sustainability", "Low-Cost Setup & Self-Sustaining Operations", "Speaker: Aayush Raj Pandey (1MV25IC001)")
    add_footer(s9, 9)

    b_box = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.65), Inches(1.55), Inches(6.9), Inches(5.15))
    b_box.fill.solid()
    b_box.fill.fore_color.rgb = C_WHITE
    b_box.line.color.rgb = C_BORDER
    s9.shapes.add_picture(str(budget_chart), Inches(0.8), Inches(1.95), width=Inches(6.6))

    add_card(
        s9, 7.8, 1.55, 4.85, 2.45,
        "Funding & Cost Reduction",
        [
            "Gram Panchayat / 15th Finance Commission Education Grant.",
            "CSR / NGO refurbishment for desktops and bookshelves.",
            "60%+ book inventory sourced via zero-cost donation drives."
        ],
        accent=C_EMERALD
    )
    add_card(
        s9, 7.8, 4.2, 4.85, 2.5,
        "Recurring Monthly Cost (~Rs. 2,500)",
        [
            "Newspapers, magazines & internet/electricity sharing via Panchayat Bhavan.",
            "Zero-salary volunteer & NSS/college student mentorship rotation.",
            "Annual book-repair & fresh title drive on Independence Day."
        ],
        accent=C_TERRA
    )

    set_notes(s9, "Speaker: Aayush Raj Pandey (1MV25IC001). Explain the Rs. 45,000 setup breakdown and low monthly upkeep, then hand over to Nayan Sharma.")

    # ---------------- SLIDE 10: COMMUNITY ENGAGEMENT ----------------
    s10 = prs.slides.add_slide(blank)
    set_slide_bg(s10, C_BG)
    add_header(s10, "09 • Community Programs", "Keeping the Library Alive Every Day of the Week", "Speaker: Nayan Sharma (1MV25IC035)")
    add_footer(s10, 10)

    if community_img.exists():
        cframe = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.65), Inches(1.55), Inches(5.4), Inches(4.25))
        cframe.fill.solid()
        cframe.fill.fore_color.rgb = C_WHITE
        cframe.line.color.rgb = C_BORDER
        s10.shapes.add_picture(str(community_img), Inches(0.8), Inches(1.7), width=Inches(5.1))

    cap = s10.shapes.add_textbox(Inches(0.65), Inches(5.92), Inches(5.4), Inches(0.85))
    ctf = cap.text_frame
    ctf.word_wrap = True
    cp = ctf.paragraphs[0]
    cp.text = "Active Community Participation: Children, youth aspirants, and farmers sharing one inclusive civic space."
    cp.font.name = "Calibri"
    cp.font.size = Pt(12.5)
    cp.font.italic = True
    cp.font.color.rgb = C_MUTED

    programs = [
        ("Mon & Thu • Bal Vachanalaya", "Illustrated storytelling, reading fluency games, and science toy demos for primary students."),
        ("Wednesday • Digital & Cyber Clinic", "Hands-on UPI safety training, DigiLocker setup, and scholarship form assistance."),
        ("Saturday • Kisan & SHG Desk", "Soil health card reading, organic composting guides, and Panchayat welfare checklists."),
        ("Sunday • Yuva Sankalp Circle", "Timed mock tests, newspaper discussion, and peer mentoring for KPSC/SSC/Banking."),
    ]
    for i, (pt, pd) in enumerate(programs):
        add_card(s10, 6.35, 1.55 + i * 1.32, 6.3, 1.18, pt, [pd], accent=C_EMERALD if i % 2 == 0 else C_TERRA)

    set_notes(s10, "Speaker: Nayan Sharma (1MV25IC035). Highlight the four recurring weekly programs that make the Panchayat Library a living community hub.")

    # ---------------- SLIDE 11: IMPACT & CHALLENGES ----------------
    s11 = prs.slides.add_slide(blank)
    set_slide_bg(s11, C_BG)
    add_header(s11, "10 • Impact & Risk Mitigation", "Expected Community Impact & Practical Safeguards", "Speaker: Nayan Sharma (1MV25IC035)")
    add_footer(s11, 11)

    metrics = [
        ("500+", "Initial Books Cataloged"),
        ("150+", "Free Member Passes (Yr 1)"),
        ("4 / wk", "Community Workshops"),
        ("100%", "Free Access for All"),
    ]
    for i, (val, lbl) in enumerate(metrics):
        mx = 0.65 + i * 3.08
        card = s11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(mx), Inches(1.55), Inches(2.88), Inches(1.35))
        card.fill.solid()
        card.fill.fore_color.rgb = C_EMERALD if i % 2 == 0 else C_TERRA
        card.line.fill.background()
        tf = card.text_frame
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p1 = tf.paragraphs[0]
        p1.alignment = PP_ALIGN.CENTER
        p1.text = val
        p1.font.name = "Georgia"
        p1.font.size = Pt(28)
        p1.font.bold = True
        p1.font.color.rgb = C_WHITE
        p2 = tf.add_paragraph()
        p2.alignment = PP_ALIGN.CENTER
        p2.text = lbl
        p2.font.name = "Calibri"
        p2.font.size = Pt(12)
        p2.font.color.rgb = RGBColor(0xF5, 0xF5, 0xF5)

    add_card(
        s11, 0.65, 3.15, 5.9, 3.55,
        "Anticipated Challenges",
        [
            "Irregular footfall after initial launch enthusiasm.",
            "Book loss, damage, or unreturned borrowed copies.",
            "Power outages or intermittent rural internet connectivity.",
            "Maintaining volunteer continuity across academic semesters."
        ],
        accent=C_TERRA
    )
    add_card(
        s11, 6.8, 3.15, 5.85, 3.55,
        "Built-In Mitigation Strategies",
        [
            "Weekly school tie-ups, exam circles & farmer clinics drive steady visits.",
            "Unique Book IDs + Member Card tracking in our web portal ensure accountability.",
            "Offline DIKSHA/NCERT packs + solar inverter backup remove internet dependency.",
            "Gram Panchayat Committee + rotating youth fellows co-manage operations."
        ],
        accent=C_EMERALD
    )

    set_notes(s11, "Speaker: Nayan Sharma (1MV25IC035). Present the measurable impact targets and explain how common operational risks are proactively solved.")

    # ---------------- SLIDE 12: CONCLUSION & THANK YOU ----------------
    s12 = prs.slides.add_slide(blank)
    set_slide_bg(s12, C_EMERALD)

    tb_c = s12.shapes.add_textbox(Inches(0.8), Inches(0.85), Inches(11.7), Inches(1.5))
    tf_c = tb_c.text_frame
    tf_c.word_wrap = True
    pc1 = tf_c.paragraphs[0]
    pc1.text = "Building Stronger Villages, One Book & One Click at a Time"
    pc1.font.name = "Georgia"
    pc1.font.size = Pt(30)
    pc1.font.bold = True
    pc1.font.color.rgb = C_WHITE
    pc1.space_after = Pt(10)

    pc2 = tf_c.add_paragraph()
    pc2.text = "A Panchayat Library is a small, high-impact investment that turns local civic buildings into engines of literacy, employability, and digital inclusion."
    pc2.font.name = "Calibri"
    pc2.font.size = Pt(15)
    pc2.font.color.rgb = RGBColor(0xD8, 0xE6, 0xDF)

    # Team Contributions Cards
    contribs = [
        ("Anmol", "1MV25IC007", "Project Lead, Needs Survey & Panchayat Coordination"),
        ("Harshit", "1MV25IC022", "Space Zoning, Infrastructure & Book Curation"),
        ("Aayush Raj Pandey", "1MV25IC001", "Working Library Website & Digital Portal"),
        ("Nayan Sharma", "1MV25IC035", "Community Programs, Drives & Sustainability"),
    ]
    for idx, (nm, usn, role) in enumerate(contribs):
        cx = 0.8 + idx * 2.98
        card = s12.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(cx), Inches(2.75), Inches(2.78), Inches(2.45))
        card.fill.solid()
        card.fill.fore_color.rgb = RGBColor(0x13, 0x31, 0x24)
        card.line.color.rgb = C_GOLD
        card.line.width = Pt(1.2)
        tf = card.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = Inches(0.18)
        tf.margin_top = Inches(0.22)
        p1 = tf.paragraphs[0]
        p1.text = nm
        p1.font.name = "Georgia"
        p1.font.size = Pt(15.5)
        p1.font.bold = True
        p1.font.color.rgb = C_WHITE
        p2 = tf.add_paragraph()
        p2.text = usn
        p2.font.name = "Consolas"
        p2.font.size = Pt(12)
        p2.font.color.rgb = C_GOLD
        p2.space_after = Pt(10)
        p3 = tf.add_paragraph()
        p3.text = role
        p3.font.name = "Calibri"
        p3.font.size = Pt(12.5)
        p3.font.color.rgb = RGBColor(0xE0, 0xEC, 0xE5)

    # Thank you + Q&A box
    ty = s12.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.6), Inches(11.7), Inches(1.05))
    ty.fill.solid()
    ty.fill.fore_color.rgb = C_TERRA
    ty.line.fill.background()
    tf_ty = ty.text_frame
    tf_ty.vertical_anchor = MSO_ANCHOR.MIDDLE
    pty = tf_ty.paragraphs[0]
    pty.alignment = PP_ALIGN.CENTER
    pty.text = "Thank You!  •  We Welcome Your Questions & Feedback  •  Live Website Demo Ready"
    pty.font.name = "Georgia"
    pty.font.size = Pt(18)
    pty.font.bold = True
    pty.font.color.rgb = C_WHITE

    set_notes(s12, "Speaker: Nayan Sharma (1MV25IC035). Summarize the project's key message, acknowledge each member's contribution, and invite the panel for Q&A and the live website walkthrough.")

    prs.save(OUTPUT_PPT)
    print(f"Presentation saved successfully to: {OUTPUT_PPT}")


if __name__ == "__main__":
    build_presentation()
