import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor

# ==============================================================================
# COLOR PALETTE SPECIFICATION (High Contrast, Professional Academic Theme)
# ==============================================================================
NAVY_DEEP     = RGBColor(11, 23, 44)       # #0B172C - Dominant Deep Navy
NAVY_PANEL    = RGBColor(18, 34, 64)       # #122240 - Dark Card / Diagram Background
NAVY_BORDER   = RGBColor(30, 58, 102)      # #1E3A66 - Dark Container Border
BLUE_PRIMARY  = RGBColor(29, 78, 216)      # #1D4ED8 - Core Primary Blue
BLUE_ACCENT   = RGBColor(37, 99, 235)      # #2563EB - Vibrant Accent
CYAN_ACCENT   = RGBColor(14, 165, 233)     # #0EA5E9 - Technical Highlight Cyan
CYAN_LIGHT    = RGBColor(224, 242, 254)    # #E0F2FE - Light Cyan Tint
BG_CANVAS     = RGBColor(248, 250, 252)    # #F8FAFC - Main Slide Canvas
WHITE         = RGBColor(255, 255, 255)    # #FFFFFF - Crisp White
BORDER_LIGHT  = RGBColor(226, 232, 240)    # #E2E8F0 - Light Border Line
TEXT_MAIN     = RGBColor(15, 23, 42)       # #0F172A - Body Text Primary
TEXT_MUTED    = RGBColor(100, 116, 139)    # #64748B - Secondary Muted Text
TEXT_LIGHT    = RGBColor(241, 245, 249)    # #F1F5F9 - Text on Dark Backgrounds

# Semantic Alert & Status Colors
RED_ALERT     = RGBColor(225, 29, 72)      # #E11D48 - Conflict / Collision
RED_BG        = RGBColor(255, 241, 242)    # #FFF1F2 - Soft Red Card Fill
RED_BORDER    = RGBColor(254, 205, 211)    # #FECDD3 - Red Card Border

GREEN_SUCCESS = RGBColor(16, 185, 129)     # #10B981 - Valid / Approved / Passed
GREEN_BG      = RGBColor(240, 253, 244)    # #F0FDF4 - Soft Green Card Fill
GREEN_BORDER  = RGBColor(187, 247, 208)    # #BBF7D0 - Green Card Border

AMBER_WARN    = RGBColor(217, 119, 6)      # #D97706 - Warning / Under Review / Lunch
AMBER_BG      = RGBColor(254, 243, 199)    # #FEF3C7 - Soft Amber Fill
AMBER_BORDER  = RGBColor(253, 230, 138)    # #FDE68A - Amber Border

CODE_BG       = RGBColor(15, 23, 42)       # #0F172A - Code Box Dark
CODE_BORDER   = RGBColor(51, 65, 85)       # #334155 - Code Box Border
CODE_TEXT     = RGBColor(226, 232, 240)    # #E2E8F0 - Code Light Monospace

SLIDE_WIDTH   = Inches(13.333)
SLIDE_HEIGHT  = Inches(7.500)

prs = Presentation()
prs.slide_width  = SLIDE_WIDTH
prs.slide_height = SLIDE_HEIGHT
blank_layout = prs.slide_layouts[6]

# ==============================================================================
# PRECISION LAYOUT & SHAPE BUILDERS
# ==============================================================================
def apply_canvas_background(slide, color=BG_CANVAS):
    """Fills the entire slide canvas."""
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SLIDE_WIDTH, SLIDE_HEIGHT)
    bg.fill.solid()
    bg.fill.fore_color.rgb = color
    bg.line.color.rgb = color
    return bg

def add_header_banner(slide, slide_num, category, title, subtitle):
    """Creates a consistent, perfectly aligned top header banner."""
    # Dark Banner
    banner = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SLIDE_WIDTH, Inches(1.15))
    banner.fill.solid()
    banner.fill.fore_color.rgb = NAVY_DEEP
    banner.line.color.rgb = NAVY_DEEP

    # Cyan Accent Stripe
    stripe = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Inches(1.15), SLIDE_WIDTH, Inches(0.05))
    stripe.fill.solid()
    stripe.fill.fore_color.rgb = CYAN_ACCENT
    stripe.line.color.rgb = CYAN_ACCENT

    # Text Box Container
    tb = slide.shapes.add_textbox(Inches(0.7), Inches(0.12), Inches(10.8), Inches(0.95))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

    p_cat = tf.paragraphs[0]
    p_cat.text = category.upper()
    p_cat.font.size = Pt(10)
    p_cat.font.bold = True
    p_cat.font.color.rgb = CYAN_ACCENT
    p_cat.font.name = 'Calibri'
    p_cat.space_after = Pt(2)

    p_title = tf.add_paragraph()
    p_title.text = title
    p_title.font.size = Pt(20)
    p_title.font.bold = True
    p_title.font.color.rgb = WHITE
    p_title.font.name = 'Calibri'
    p_title.space_after = Pt(2)

    p_sub = tf.add_paragraph()
    p_sub.text = subtitle
    p_sub.font.size = Pt(10.5)
    p_sub.font.color.rgb = RGBColor(203, 213, 225)
    p_sub.font.name = 'Calibri'

    # Slide Number Badge
    badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(11.85), Inches(0.35), Inches(0.85), Inches(0.42))
    badge.fill.solid()
    badge.fill.fore_color.rgb = NAVY_PANEL
    badge.line.color.rgb = CYAN_ACCENT
    badge.line.width = Pt(1.2)
    btf = badge.text_frame
    btf.vertical_anchor = MSO_ANCHOR.MIDDLE
    bp = btf.paragraphs[0]
    bp.text = f"{slide_num:02d} / 12"
    bp.font.size = Pt(11)
    bp.font.bold = True
    bp.font.color.rgb = WHITE
    bp.font.name = 'Calibri'
    bp.alignment = PP_ALIGN.CENTER

    add_footer_banner(slide)

def add_footer_banner(slide):
    """Standard bottom footer bar with slide boundary safety."""
    tb = slide.shapes.add_textbox(Inches(0.7), Inches(7.15), Inches(11.933), Inches(0.28))
    tf = tb.text_frame
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.text = "Smart Timetable Management System | Academic Project Presentation | Final Year B.Tech CSE"
    p.font.size = Pt(9)
    p.font.color.rgb = TEXT_MUTED
    p.font.name = 'Calibri'

def create_card_panel(slide, left, top, width, height, title=None, fill_color=WHITE, border_color=BORDER_LIGHT, title_color=NAVY_DEEP, badge_text=None):
    """Builds a container panel with proper padding and optional title/badge."""
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    card.fill.solid()
    card.fill.fore_color.rgb = fill_color
    card.line.color.rgb = border_color
    card.line.width = Pt(1.2)

    if title:
        header_tb = slide.shapes.add_textbox(left + Inches(0.22), top + Inches(0.14), width - Inches(0.44), Inches(0.38))
        htf = header_tb.text_frame
        htf.margin_left = htf.margin_top = htf.margin_right = htf.margin_bottom = 0
        hp = htf.paragraphs[0]
        hp.text = title
        hp.font.size = Pt(12.5)
        hp.font.bold = True
        hp.font.color.rgb = title_color
        hp.font.name = 'Calibri'

    if badge_text:
        badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left + width - Inches(1.4), top + Inches(0.14), Inches(1.2), Inches(0.28))
        badge.fill.solid()
        badge.fill.fore_color.rgb = CYAN_LIGHT
        badge.line.color.rgb = CYAN_ACCENT
        badge.line.width = Pt(1)
        btf = badge.text_frame
        btf.vertical_anchor = MSO_ANCHOR.MIDDLE
        bp = btf.paragraphs[0]
        bp.text = badge_text
        bp.font.size = Pt(8.5)
        bp.font.bold = True
        bp.font.color.rgb = BLUE_PRIMARY
        bp.alignment = PP_ALIGN.CENTER

    return card

def add_bullet_item(tf, bold_label, text_body, pt_size=10, bold_color=BLUE_PRIMARY, body_color=TEXT_MAIN, space_after=4):
    """Appends an elegantly formatted bullet point with bold lead-in."""
    p = tf.add_paragraph()
    p.font.size = Pt(pt_size)
    p.font.name = 'Calibri'
    p.space_after = Pt(space_after)

    r_bold = p.add_run()
    r_bold.text = bold_label + " "
    r_bold.font.bold = True
    r_bold.font.color.rgb = bold_color

    r_body = p.add_run()
    r_body.text = text_body
    r_body.font.bold = False
    r_body.font.color.rgb = body_color

# ==============================================================================
# SLIDE 1: PROJECT TITLE SLIDE
# ==============================================================================
s1 = prs.slides.add_slide(blank_layout)
apply_canvas_background(s1, NAVY_DEEP)

# Geometric Decorative Accents
acc1 = s1.shapes.add_shape(MSO_SHAPE.RIGHT_TRIANGLE, Inches(9.2), Inches(0), Inches(4.133), Inches(7.5))
acc1.fill.solid()
acc1.fill.fore_color.rgb = NAVY_PANEL
acc1.line.color.rgb = NAVY_PANEL
acc1.rotation = 180

acc2 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.2), Inches(1.6), Inches(0.06))
acc2.fill.solid()
acc2.fill.fore_color.rgb = CYAN_ACCENT
acc2.line.color.rgb = CYAN_ACCENT

# Title & Subtitle Box
tb1 = s1.shapes.add_textbox(Inches(0.8), Inches(1.4), Inches(9.8), Inches(2.9))
tf1 = tb1.text_frame
tf1.word_wrap = True
tf1.margin_left = tf1.margin_top = tf1.margin_right = tf1.margin_bottom = 0

p_badge = tf1.paragraphs[0]
p_badge.text = "FINAL YEAR MAJOR PROJECT PRESENTATION | B.TECH CSE"
p_badge.font.size = Pt(11)
p_badge.font.bold = True
p_badge.font.color.rgb = CYAN_ACCENT
p_badge.space_after = Pt(6)

p_title = tf1.add_paragraph()
p_title.text = "Smart Timetable Management System"
p_title.font.size = Pt(36)
p_title.font.bold = True
p_title.font.color.rgb = WHITE
p_title.space_after = Pt(8)

p_sub = tf1.add_paragraph()
p_sub.text = "An Enterprise-Grade, Multi-Department Timetable Scheduling Platform with Real-Time Collision Detection, Database-Enforced Atomic Slot Reservations, and Multi-Tier Review Workflow"
p_sub.font.size = Pt(13.5)
p_sub.font.color.rgb = RGBColor(203, 213, 225)

# 3 Focus Cards
pills_data = [
    ("Core Focus 1", "Conflict-Free Timetable Management", "Hierarchical academic structure, fixed faculty mappings, and interactive weekly grid.", BLUE_ACCENT),
    ("Core Focus 2", "Real-Time Collision Detection", "Instant client-side feedback coupled with authoritative backend validation rejecting double-bookings.", RED_ALERT),
    ("Core Focus 3", "Atomic Verification & Approval", "Formal Draft -> Review -> Publish lifecycle backed by MySQL unique reservation constraints.", GREEN_SUCCESS)
]
for i, (tag, title, desc, col) in enumerate(pills_data):
    card = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8 + i * 3.95), Inches(4.55), Inches(3.75), Inches(1.35))
    card.fill.solid()
    card.fill.fore_color.rgb = NAVY_PANEL
    card.line.color.rgb = col
    card.line.width = Pt(1.5)
    ctf = card.text_frame
    ctf.margin_top = Inches(0.12)
    ctf.margin_left = Inches(0.2)
    ctf.margin_right = Inches(0.2)
    cp1 = ctf.paragraphs[0]
    cp1.text = tag.upper()
    cp1.font.size = Pt(9.5)
    cp1.font.bold = True
    cp1.font.color.rgb = col
    cp1.space_after = Pt(2)
    cp2 = ctf.add_paragraph()
    cp2.text = title
    cp2.font.size = Pt(11.5)
    cp2.font.bold = True
    cp2.font.color.rgb = WHITE
    cp2.space_after = Pt(2)
    cp3 = ctf.add_paragraph()
    cp3.text = desc
    cp3.font.size = Pt(9.5)
    cp3.font.color.rgb = RGBColor(203, 213, 225)

# Bottom Tech Stack Bar
meta = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(6.15), Inches(11.733), Inches(0.85))
meta.fill.solid()
meta.fill.fore_color.rgb = RGBColor(15, 30, 58)
meta.line.color.rgb = RGBColor(30, 58, 102)
mtf = meta.text_frame
mtf.margin_top = Inches(0.12)
mtf.margin_left = Inches(0.25)
mp = mtf.paragraphs[0]
mp.text = "Technologies: Python 3.12 | Django 5.x REST Framework | MySQL 8.x InnoDB | Redis & Channels WebSockets | React 18 & TypeScript"
mp.font.size = Pt(10)
mp.font.color.rgb = RGBColor(148, 163, 184)
mp2 = mtf.add_paragraph()
mp2.text = "Presented to: Department Project Evaluation Committee & External Academic Examiner"
mp2.font.size = Pt(10)
mp2.font.bold = True
mp2.font.color.rgb = WHITE

# ==============================================================================
# SLIDE 2: PROBLEM STATEMENT & PROJECT OBJECTIVES
# ==============================================================================
s2 = prs.slides.add_slide(blank_layout)
apply_canvas_background(s2)
add_header_banner(s2, 2, "Academic Motivation", "Problem Statement & Project Objectives", 
                  "Transforming manual, error-prone university scheduling into an authoritative, conflict-free digital architecture")

# Left Column: Problems (Red Card)
c_left = create_card_panel(s2, Inches(0.8), Inches(1.35), Inches(5.7), Inches(5.6), 
                           "Challenges of Manual Timetable Scheduling", WHITE, RED_BORDER, RED_ALERT, "Current Issues")
tb_l = s2.shapes.add_textbox(Inches(1.02), Inches(1.85), Inches(5.26), Inches(4.95))
tf_l = tb_l.text_frame
tf_l.word_wrap = True
tf_l.margin_left = tf_l.margin_top = tf_l.margin_right = tf_l.margin_bottom = 0

add_bullet_item(tf_l, "Faculty Double-Booking:", 
                "Teachers assigned across multiple branches or departments are frequently scheduled during identical time slots due to isolated departmental spreadsheets.", pt_size=10, bold_color=RED_ALERT, space_after=6)
add_bullet_item(tf_l, "Classroom & Lab Conflicts:", 
                "Physical rooms and high-demand specialized computing/hardware labs are mistakenly allocated to concurrent classes without capacity or type checks.", pt_size=10, bold_color=RED_ALERT, space_after=6)
add_bullet_item(tf_l, "Student Cohort Clashes:", 
                "Students in the same semester and section face simultaneous lectures or overlapping lab batches due to lack of synchronized cohort scheduling.", pt_size=10, bold_color=RED_ALERT, space_after=6)
add_bullet_item(tf_l, "Complex Delivery Violations:", 
                "Inability to manually enforce institutional contact rules: 2-credit labs requiring 3 continuous slots, 3/4-credit theory spreads, and lunch boundaries.", pt_size=10, bold_color=RED_ALERT, space_after=6)
add_bullet_item(tf_l, "Fragile Approval & Schedule Drift:", 
                "Manual edits post-approval produce unverified changes, silent collisions, and an absence of historical change auditing.", pt_size=10, bold_color=RED_ALERT, space_after=6)

# Right Column: Engineered Solutions (Blue Card)
c_right = create_card_panel(s2, Inches(6.8), Inches(1.35), Inches(5.7), Inches(5.6), 
                            "Engineered System Solutions & Objectives", WHITE, BORDER_LIGHT, BLUE_PRIMARY, "Our Solution")
tb_r = s2.shapes.add_textbox(Inches(7.02), Inches(1.85), Inches(5.26), Inches(4.95))
tf_r = tb_r.text_frame
tf_r.word_wrap = True
tf_r.margin_left = tf_r.margin_top = tf_r.margin_right = tf_r.margin_bottom = 0

add_bullet_item(tf_r, "Centralized Cross-Branch Data:", 
                "Single relational database manages 8+ departments, varied branch lengths (B.Tech, MCA, M.Tech), fixed faculty assignments, and facilities.", pt_size=10, bold_color=BLUE_PRIMARY, space_after=6)
add_bullet_item(tf_r, "Real-Time Conflict Detection:", 
                "Client-side debounced pre-validation coupled with authoritative backend validation prevents any double-booking before saving.", pt_size=10, bold_color=BLUE_PRIMARY, space_after=6)
add_bullet_item(tf_r, "Database-Level Reservation Locks:", 
                "Dedicated slot-reservation tables with composite unique keys physically prohibit race conditions and concurrent double-bookings.", pt_size=10, bold_color=BLUE_PRIMARY, space_after=6)
add_bullet_item(tf_r, "Automated Institutional Constraints:", 
                "Strict enforcement of mandatory 12:30–14:00 lunch break, 3-hour lab start slot restrictions, room capacity limits, and weekly meeting quotas.", pt_size=10, bold_color=BLUE_PRIMARY, space_after=6)
add_bullet_item(tf_r, "Formal Lifecycle & Audit Trail:", 
                "Multi-tier Draft -> Under Review -> Published approval state machine with comprehensive ScheduleChangeAudit logging for full accountability.", pt_size=10, bold_color=BLUE_PRIMARY, space_after=6)

# ==============================================================================
# SLIDE 3: SYSTEM ARCHITECTURE
# ==============================================================================
s3 = prs.slides.add_slide(blank_layout)
apply_canvas_background(s3)
add_header_banner(s3, 3, "Technical Infrastructure", "System Architecture & Request Lifecycle", 
                  "Full-stack decoupled architecture integrating Django 5, DRF, MySQL 8, Redis, Channels, and React 18")

# 4 Layer Columns
col_width = Inches(2.78)
col_gap   = Inches(0.19)
left_col_0 = Inches(0.8)
left_col_1 = Inches(0.8) + (col_width + col_gap)
left_col_2 = Inches(0.8) + 2 * (col_width + col_gap)
left_col_3 = Inches(0.8) + 3 * (col_width + col_gap)

layers_data = [
    ("1. Frontend Client Layer", "React 18 + TS (Vite)", [
        ("UI Components:", "Custom Timetable Planner Grid, Drag-and-Drop / Slot Selector, Sidebar Offerings"),
        ("State & Cache:", "TanStack Query v5 with optimistic queries, debounced validation triggers"),
        ("Styling & Icons:", "Tailwind CSS responsive design with dark mode, Lucide React icons"),
        ("WebSocket Client:", "Native WebSocket client connecting to /ws/timetable/{version_id}/")
    ], left_col_0),

    ("2. Gateway & API Layer", "ASGI Daphne + DRF", [
        ("REST Endpoints:", "JWT-authenticated API views for validation, meetings, audits, and versions"),
        ("RBAC Security:", "Super Admin, Branch Coordinator, Professor role permissions & branch scoping"),
        ("WebSocket Routing:", "Django Channels consumers handling real-time revision sync & conflict broadcast"),
        ("API Contracts:", "drf-spectacular OpenAPI 3 schemas for strictly-typed serialization")
    ], left_col_1),

    ("3. Business Services", "Core Scheduling Engine", [
        ("TimetableValidator:", "Authoritative 11-rule engine evaluating conflicts, room types, capacities, lunch breaks"),
        ("ReservationService:", "Transactional unit executing atomic 10-step save and slot reservation locking"),
        ("PublicationService:", "Governs Draft -> Under Review -> Published transitions & full sweep verification"),
        ("Celery Workers:", "Asynchronous Celery tasks with Redis broker for OR-Tools CP-SAT scheduler")
    ], left_col_2),

    ("4. Persistence Layer", "MySQL 8 InnoDB + Redis", [
        ("Relational Core:", "MySQL 8.x InnoDB with strict SQL mode, foreign keys, utf8mb4 encoding"),
        ("Reservation Tables:", "Unique constraints on (schedule_version, faculty/room/group, weekday, slot)"),
        ("Audit Logging:", "JSONField snapshots of before_json and after_json mutation records"),
        ("Redis In-Memory:", "Redis 6.x+ powering Celery task queues and Channels WebSocket broadcast layer")
    ], left_col_3)
]

for title, sub, bullets, left_pos in layers_data:
    create_card_panel(s3, left_pos, Inches(1.35), col_width, Inches(4.3), title, WHITE, BORDER_LIGHT, NAVY_DEEP)
    
    # Subtitle
    stb = s3.shapes.add_textbox(left_pos + Inches(0.18), Inches(1.78), col_width - Inches(0.36), Inches(0.3))
    stf = stb.text_frame
    stf.margin_left = stf.margin_top = stf.margin_right = stf.margin_bottom = 0
    sp = stf.paragraphs[0]
    sp.text = sub
    sp.font.size = Pt(9.5)
    sp.font.bold = True
    sp.font.color.rgb = CYAN_ACCENT

    # Bullets
    btb = s3.shapes.add_textbox(left_pos + Inches(0.18), Inches(2.15), col_width - Inches(0.36), Inches(3.35))
    btf = btb.text_frame
    btf.word_wrap = True
    btf.margin_left = btf.margin_top = btf.margin_right = btf.margin_bottom = 0
    for bp_title, bp_text in bullets:
        add_bullet_item(btf, bp_title, bp_text, pt_size=9, space_after=3)

# Bottom Architecture Diagram / Flow Bar (Rendered with 4 Structured Flowchart Boxes)
c_flow = create_card_panel(s3, Inches(0.8), Inches(5.8), Inches(11.733), Inches(1.2), 
                           "End-to-End Request Journey Flow", NAVY_PANEL, NAVY_BORDER, WHITE)

flow_steps = [
    ("1. Client Action", "Coordinator drags lecture or clicks slot\nTriggers debounced validation", Inches(1.0)),
    ("2. Authoritative Check", "POST /api/timetable/validate\nEvaluates 11 constraint rules", Inches(3.85)),
    ("3. Atomic Commit", "POST /api/timetable/meetings\nLocks reservations in MySQL InnoDB", Inches(6.7)),
    ("4. Real-Time Broadcast", "Django Channels & Redis push event\nRevision counter synced on all clients", Inches(9.55))
]

for st_title, st_desc, st_left in flow_steps:
    box = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, st_left, Inches(6.22), Inches(2.6), Inches(0.65))
    box.fill.solid()
    box.fill.fore_color.rgb = NAVY_DEEP
    box.line.color.rgb = CYAN_ACCENT
    box.line.width = Pt(1)
    btf = box.text_frame
    btf.margin_top = Inches(0.06)
    btf.margin_left = Inches(0.1)
    btf.margin_right = Inches(0.1)
    p1 = btf.paragraphs[0]
    p1.text = st_title
    p1.font.size = Pt(9)
    p1.font.bold = True
    p1.font.color.rgb = CYAN_ACCENT
    p2 = btf.add_paragraph()
    p2.text = st_desc
    p2.font.size = Pt(7.8)
    p2.font.color.rgb = RGBColor(226, 232, 240)

# Connectors between flow steps
for arrow_left in [Inches(3.63), Inches(6.48), Inches(9.33)]:
    arr = s3.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, arrow_left, Inches(6.42), Inches(0.18), Inches(0.22))
    arr.fill.solid()
    arr.fill.fore_color.rgb = CYAN_ACCENT
    arr.line.color.rgb = CYAN_ACCENT

# ==============================================================================
# SLIDE 4: DATABASE DESIGN & ER DIAGRAM (COMPLETE REDESIGN)
# ==============================================================================
s4 = prs.slides.add_slide(blank_layout)
apply_canvas_background(s4)
add_header_banner(s4, 4, "Data Modeling", "Database Design & Entity Relationship Architecture", 
                  "Comprehensive relational schema engineered in MySQL 8.x InnoDB with atomic conflict-reservation tables")

# Left Section: 3 Balanced Explanation Cards
# Card 1: Academic Hierarchy
create_card_panel(s4, Inches(0.8), Inches(1.35), Inches(5.4), Inches(1.75), 
                  "1. Academic Hierarchy & Offerings", WHITE, BORDER_LIGHT, NAVY_DEEP, "Domain Model")
tb_e1 = s4.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(5.0), Inches(1.2))
tfe1 = tb_e1.text_frame
tfe1.word_wrap = True
tfe1.margin_left = tfe1.margin_top = tfe1.margin_right = tfe1.margin_bottom = 0
add_bullet_item(tfe1, "Department 1:N Branch:", "Branch defines degree (e.g. B.Tech, MCA) & max_semesters (8, 6, 4).", pt_size=9, space_after=2)
add_bullet_item(tfe1, "Cohort 1:N InstructionGroup:", "Instruction groups (e.g. 3A-L1, 3A-L2) represent atomic student units.", pt_size=9, space_after=2)
add_bullet_item(tfe1, "Course 1:1 CourseDeliveryRule:", "Stores weekly_meetings and duration_slots (e.g. 2 x 3 slots for lab).", pt_size=9, space_after=2)
add_bullet_item(tfe1, "TeachingAssignment:", "Pre-mapped binding: CourseOffering + Professor + InstructionGroup (nullable).", pt_size=9, space_after=2)

# Card 2: Facilities, Users & Availability
create_card_panel(s4, Inches(0.8), Inches(3.22), Inches(5.4), Inches(1.5), 
                  "2. Facilities, Users & Availability", WHITE, BORDER_LIGHT, NAVY_DEEP, "Resources")
tb_e2 = s4.shapes.add_textbox(Inches(1.0), Inches(3.67), Inches(5.0), Inches(0.98))
tfe2 = tb_e2.text_frame
tfe2.word_wrap = True
tfe2.margin_left = tfe2.margin_top = tfe2.margin_right = tfe2.margin_bottom = 0
add_bullet_item(tfe2, "Campus 1:N Building 1:N Room:", "Room stores room_type (CLASSROOM, LABS) and capacity (e.g. 60).", pt_size=9, space_after=2)
add_bullet_item(tfe2, "User & Role Assignments:", "Roles: SUPER_ADMIN, BRANCH_COORDINATOR (branch-scoped), PROFESSOR.", pt_size=9, space_after=2)
add_bullet_item(tfe2, "Unavailability Models:", "ProfessorUnavailability and RoomUnavailability store weekday/date blocks.", pt_size=9, space_after=2)

# Card 3: Conflict Reservation Tables
create_card_panel(s4, Inches(0.8), Inches(4.84), Inches(5.4), Inches(2.15), 
                  "3. Core Timetable & Conflict-Reservation Tables", WHITE, RED_BORDER, RED_ALERT, "Core Protection")
tb_e3 = s4.shapes.add_textbox(Inches(1.0), Inches(5.29), Inches(5.0), Inches(1.6))
tfe3 = tb_e3.text_frame
tfe3.word_wrap = True
tfe3.margin_left = tfe3.margin_top = tfe3.margin_right = tfe3.margin_bottom = 0
add_bullet_item(tfe3, "ScheduleVersion:", "Lifecycle controller with version_no, status (DRAFT, PUBLISHED), revision.", pt_size=9, bold_color=RED_ALERT, space_after=2)
add_bullet_item(tfe3, "ScheduledMeeting:", "FK to ScheduleVersion, TeachingAssignment, Room; stores weekday, start_slot, duration.", pt_size=9, bold_color=RED_ALERT, space_after=2)
add_bullet_item(tfe3, "ProfessorSlotReservation:", "UNIQUE (schedule_version_id, professor_id, weekday, slot_no) -> Prevents faculty clash.", pt_size=9, bold_color=RED_ALERT, space_after=2)
add_bullet_item(tfe3, "RoomSlotReservation:", "UNIQUE (schedule_version_id, room_id, weekday, slot_no) -> Prevents room clash.", pt_size=9, bold_color=RED_ALERT, space_after=2)
add_bullet_item(tfe3, "GroupSlotReservation:", "UNIQUE (schedule_version_id, group_id, weekday, slot_no) -> Prevents cohort clash.", pt_size=9, bold_color=RED_ALERT, space_after=2)

# Right Section: NATIVE ER DIAGRAM (Completely Redesigned using PowerPoint Shapes & Connectors)
c_diag = create_card_panel(s4, Inches(6.4), Inches(1.35), Inches(6.133), Inches(5.64), 
                           "Entity Relationship Architecture Diagram", NAVY_PANEL, NAVY_BORDER, WHITE)

# Helper to build an ER Box
def draw_er_entity(slide, left, top, width, height, entity_name, attrs, header_color=BLUE_PRIMARY, border_color=BORDER_LIGHT):
    # Base Box
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    box.fill.solid()
    box.fill.fore_color.rgb = WHITE
    box.line.color.rgb = border_color
    box.line.width = Pt(1.2)
    
    # Entity Title Header Bar
    header = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, Inches(0.24))
    header.fill.solid()
    header.fill.fore_color.rgb = header_color
    header.line.color.rgb = header_color
    htf = header.text_frame
    htf.vertical_anchor = MSO_ANCHOR.MIDDLE
    hp = htf.paragraphs[0]
    hp.text = entity_name
    hp.font.size = Pt(8.5)
    hp.font.bold = True
    hp.font.color.rgb = WHITE
    hp.alignment = PP_ALIGN.CENTER
    
    # Attributes Box
    tb = slide.shapes.add_textbox(left + Inches(0.06), top + Inches(0.25), width - Inches(0.12), height - Inches(0.25))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    for a in attrs:
        p = tf.add_paragraph()
        p.text = a
        p.font.size = Pt(7.5)
        p.font.name = 'Consolas'
        p.font.color.rgb = TEXT_MAIN
        p.space_after = Pt(0.5)
    return box

# 1. Left Sub-Column: Academic Structure
draw_er_entity(s4, Inches(6.6), Inches(1.85), Inches(1.75), Inches(0.85), "Department", 
               ["• code (PK)", "• name: varchar"])

draw_er_entity(s4, Inches(6.6), Inches(2.95), Inches(1.75), Inches(0.95), "Branch", 
               ["• id (PK)", "• dept_id (FK)", "• code, max_sems"])

draw_er_entity(s4, Inches(6.6), Inches(4.15), Inches(1.75), Inches(0.95), "Cohort", 
               ["• id (PK)", "• branch_id (FK)", "• sem_no, section"])

draw_er_entity(s4, Inches(6.6), Inches(5.35), Inches(1.75), Inches(0.95), "InstructionGroup", 
               ["• id (PK)", "• cohort_id (FK)", "• code, size"])

# 2. Middle Sub-Column: Curriculum & Offerings
draw_er_entity(s4, Inches(8.55), Inches(1.85), Inches(1.8), Inches(0.85), "Course", 
               ["• code (PK), credit", "• course_type"])

draw_er_entity(s4, Inches(8.55), Inches(2.95), Inches(1.8), Inches(0.95), "CurriculumItem", 
               ["• id (PK)", "• branch_id (FK)", "• course_id (FK)"])

draw_er_entity(s4, Inches(8.55), Inches(4.15), Inches(1.8), Inches(0.95), "CourseOffering", 
               ["• id (PK), term_id", "• cohort_id (FK)", "• curriculum_id (FK)"])

draw_er_entity(s4, Inches(8.55), Inches(5.35), Inches(1.8), Inches(0.95), "TeachingAssignment", 
               ["• id (PK), prof_id (FK)", "• offering_id (FK)", "• group_id (FK)"])

# 3. Right Sub-Column: Timetable & Core Conflict Reservations
draw_er_entity(s4, Inches(10.55), Inches(1.85), Inches(1.8), Inches(0.85), "ScheduleVersion", 
               ["• id (PK), term_id", "• status, revision"])

draw_er_entity(s4, Inches(10.55), Inches(2.95), Inches(1.8), Inches(1.05), "ScheduledMeeting", 
               ["• id (PK), ver_id (FK)", "• assignment_id (FK)", "• room_id (FK)", "• weekday, slot, dur"], header_color=BLUE_PRIMARY)

# Core Reservation Entities (Highlighted with Semantic Colors)
draw_er_entity(s4, Inches(10.55), Inches(4.25), Inches(1.8), Inches(0.75), "ProfSlotReservation", 
               ["• UNIQUE KEY:", " (ver, prof, day, slot)"], header_color=RED_ALERT, border_color=RED_BORDER)

draw_er_entity(s4, Inches(10.55), Inches(5.1), Inches(1.8), Inches(0.75), "RoomSlotReservation", 
               ["• UNIQUE KEY:", " (ver, room, day, slot)"], header_color=AMBER_WARN, border_color=AMBER_BORDER)

draw_er_entity(s4, Inches(10.55), Inches(5.95), Inches(1.8), Inches(0.75), "GroupSlotReservation", 
               ["• UNIQUE KEY:", " (ver, grp, day, slot)"], header_color=BLUE_PRIMARY, border_color=BORDER_LIGHT)

# Directional Cardinality Arrows & Labels
# Dept -> Branch
c1 = s4.shapes.add_shape(MSO_SHAPE.DOWN_ARROW, Inches(7.4), Inches(2.72), Inches(0.12), Inches(0.2))
c1.fill.solid()
c1.fill.fore_color.rgb = CYAN_ACCENT
c1.line.color.rgb = CYAN_ACCENT

# Branch -> Cohort
c2 = s4.shapes.add_shape(MSO_SHAPE.DOWN_ARROW, Inches(7.4), Inches(3.92), Inches(0.12), Inches(0.2))
c2.fill.solid()
c2.fill.fore_color.rgb = CYAN_ACCENT
c2.line.color.rgb = CYAN_ACCENT

# Cohort -> InstructionGroup
c3 = s4.shapes.add_shape(MSO_SHAPE.DOWN_ARROW, Inches(7.4), Inches(5.12), Inches(0.12), Inches(0.2))
c3.fill.solid()
c3.fill.fore_color.rgb = CYAN_ACCENT
c3.line.color.rgb = CYAN_ACCENT

# Course -> CurriculumItem
c4 = s4.shapes.add_shape(MSO_SHAPE.DOWN_ARROW, Inches(9.4), Inches(2.72), Inches(0.12), Inches(0.2))
c4.fill.solid()
c4.fill.fore_color.rgb = CYAN_ACCENT
c4.line.color.rgb = CYAN_ACCENT

# CurriculumItem -> CourseOffering
c5 = s4.shapes.add_shape(MSO_SHAPE.DOWN_ARROW, Inches(9.4), Inches(3.92), Inches(0.12), Inches(0.2))
c5.fill.solid()
c5.fill.fore_color.rgb = CYAN_ACCENT
c5.line.color.rgb = CYAN_ACCENT

# CourseOffering -> TeachingAssignment
c6 = s4.shapes.add_shape(MSO_SHAPE.DOWN_ARROW, Inches(9.4), Inches(5.12), Inches(0.12), Inches(0.2))
c6.fill.solid()
c6.fill.fore_color.rgb = CYAN_ACCENT
c6.line.color.rgb = CYAN_ACCENT

# ScheduleVersion -> ScheduledMeeting
c7 = s4.shapes.add_shape(MSO_SHAPE.DOWN_ARROW, Inches(11.4), Inches(2.72), Inches(0.12), Inches(0.2))
c7.fill.solid()
c7.fill.fore_color.rgb = CYAN_ACCENT
c7.line.color.rgb = CYAN_ACCENT

# Horizontal Relationships:
# Cohort -> CourseOffering (1:N)
arr_h1 = s4.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(8.37), Inches(4.55), Inches(0.16), Inches(0.14))
arr_h1.fill.solid()
arr_h1.fill.fore_color.rgb = CYAN_ACCENT
arr_h1.line.color.rgb = CYAN_ACCENT

# TeachingAssignment -> ScheduledMeeting (1:N)
arr_h2 = s4.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(10.37), Inches(3.4), Inches(0.16), Inches(0.14))
arr_h2.fill.solid()
arr_h2.fill.fore_color.rgb = CYAN_ACCENT
arr_h2.line.color.rgb = CYAN_ACCENT

# ScheduledMeeting -> 3 Reservation Tables
c8 = s4.shapes.add_shape(MSO_SHAPE.DOWN_ARROW, Inches(11.4), Inches(4.02), Inches(0.12), Inches(0.2))
c8.fill.solid()
c8.fill.fore_color.rgb = RED_ALERT
c8.line.color.rgb = RED_ALERT

# Small relationship badge in diagram
dg_note = s4.shapes.add_textbox(Inches(6.6), Inches(6.45), Inches(5.7), Inches(0.35))
dgtf = dg_note.text_frame
dgtf.margin_left = dgtf.margin_top = dgtf.margin_right = dgtf.margin_bottom = 0
dp = dgtf.paragraphs[0]
dp.text = "Keys: (PK) Primary Key | (FK) Foreign Key | Composite UNIQUE KEY enforces conflict-free reservations at DB level"
dp.font.size = Pt(7.8)
dp.font.color.rgb = RGBColor(148, 163, 184)

# ==============================================================================
# SLIDE 5: TIMETABLE MANAGEMENT - CREATION & GRID REPRESENTATION
# ==============================================================================
s5 = prs.slides.add_slide(blank_layout)
apply_canvas_background(s5)
add_header_banner(s5, 5, "Core Functionality", "Timetable Management: Creation & Grid Representation", 
                  "Hierarchical scheduling workflow, contact rules, and interactive visual grid representation")

# Left Section: 2 Balanced Cards
# Card 1: Institutional Rules
create_card_panel(s5, Inches(0.8), Inches(1.35), Inches(5.4), Inches(2.7), 
                  "Institutional Rules & Slot Structure", WHITE, BORDER_LIGHT, NAVY_DEEP, "Matrix Rules")
tb_r1 = s5.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(5.0), Inches(2.15))
tfr1 = tb_r1.text_frame
tfr1.word_wrap = True
tfr1.margin_left = tfr1.margin_top = tfr1.margin_right = tfr1.margin_bottom = 0
add_bullet_item(tfr1, "8-Slot Daily Matrix:", "4 morning slots (08:30–12:30) and 4 afternoon slots (14:00–18:00).", pt_size=9.5, space_after=3)
add_bullet_item(tfr1, "Mandatory Lunch Isolation:", "12:30–14:00 is absent from slot indexes; crossing is strictly blocked.", pt_size=9.5, space_after=3)
add_bullet_item(tfr1, "3-Credit Theory Pattern:", "Exactly 3 one-hour meetings weekly distributed on distinct weekdays.", pt_size=9.5, space_after=3)
add_bullet_item(tfr1, "4-Credit Theory Pattern:", "Exactly 4 one-hour meetings weekly across Monday through Friday.", pt_size=9.5, space_after=3)
add_bullet_item(tfr1, "2-Credit Laboratory Pattern:", "Exactly 2 meetings of 3 continuous slots (08:30-11:30 or 14:00-17:00).", pt_size=9.5, space_after=3)

# Card 2: Administrative Scoping
create_card_panel(s5, Inches(0.8), Inches(4.2), Inches(5.4), Inches(2.78), 
                  "Administrative Scoping & Operations", WHITE, BORDER_LIGHT, NAVY_DEEP, "Access Scope")
tb_r2 = s5.shapes.add_textbox(Inches(1.0), Inches(4.65), Inches(5.0), Inches(2.2))
tfr2 = tb_r2.text_frame
tfr2.word_wrap = True
tfr2.margin_left = tfr2.margin_top = tfr2.margin_right = tfr2.margin_bottom = 0
add_bullet_item(tfr2, "Branch-Scoped Coordinators:", "Coordinators edit only assigned branch cohorts; cross-branch access denied.", pt_size=9.5, space_after=3)
add_bullet_item(tfr2, "Super Admin Authority:", "University-wide overview across all 8+ departments with conflict inspection.", pt_size=9.5, space_after=3)
add_bullet_item(tfr2, "Fixed Professor Allocation:", "Professor is mapped to offering at curriculum setup; coordinator only schedules room & slot.", pt_size=9.5, space_after=3)
add_bullet_item(tfr2, "Selective Bulk Clear:", "Atomic endpoint /api/timetable/clear removes cohort/branch meetings cleanly.", pt_size=9.5, space_after=3)

# Right Section: NATIVE POWERPOINT TIMETABLE TABLE
create_card_panel(s5, Inches(6.4), Inches(1.35), Inches(6.133), Inches(5.64), 
                  "Frontend Timetable Planner UI Representation", WHITE, BORDER_LIGHT, NAVY_DEEP)

# Metadata Filter Pill inside Planner Card
pill_tb = s5.shapes.add_textbox(Inches(6.6), Inches(1.78), Inches(5.733), Inches(0.28))
ptf = pill_tb.text_frame
ptf.margin_left = ptf.margin_top = ptf.margin_right = ptf.margin_bottom = 0
pp = ptf.paragraphs[0]
pp.text = "Filters: Dept: CSE | Branch: B.Tech CSE | Sem: 3 | Sec: A | Room: 101 | Version: Draft 1 [DRAFT]"
pp.font.size = Pt(8.5)
pp.font.bold = True
pp.font.color.rgb = BLUE_PRIMARY

# Add Native Table: 8 rows, 6 columns
tbl_shape = s5.shapes.add_table(8, 6, Inches(6.6), Inches(2.1), Inches(5.733), Inches(4.7))
tbl = tbl_shape.table

# Set Column Widths
tbl.columns[0].width = Inches(1.18)  # Time
tbl.columns[1].width = Inches(0.91)  # Mon
tbl.columns[2].width = Inches(0.91)  # Tue
tbl.columns[3].width = Inches(0.91)  # Wed
tbl.columns[4].width = Inches(0.91)  # Thu
tbl.columns[5].width = Inches(0.91)  # Fri

# Grid Content Data: (Time, Mon, Tue, Wed, Thu, Fri)
table_data = [
    # Row 0: Headers
    ("Slot / Time", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"),
    # Row 1: 08:30 - 09:30
    ("Slot 1\n08:30-09:30", "CS301-DBMS\nDr. Sharma", "CS303-OS\nProf. Verma", "CS301-DBMS\nDr. Sharma", "[FREE]\nAvailable", "CS303-OS\nProf. Verma"),
    # Row 2: 09:30 - 10:30
    ("Slot 2\n09:30-10:30", "CS305-CN\nDr. Rao", "CS301-DBMS\nDr. Sharma", "CS305-CN\nDr. Rao", "CS305-CN\nDr. Rao", "[FREE]\nAvailable"),
    # Row 3: 10:30 - 11:30
    ("Slot 3\n10:30-11:30", "[FREE]\nAvailable", "[FREE]\nAvailable", "[FREE]\nAvailable", "[FREE]\nAvailable", "[FREE]\nAvailable"),
    # Row 4: 11:30 - 12:30
    ("Slot 4\n11:30-12:30", "[FREE]\nAvailable", "CS303-OS\nProf. Verma", "[FREE]\nAvailable", "[FREE]\nAvailable", "CS301-DBMS\nDr. Sharma"),
    # Row 5: Lunch Break (Mandatory 12:30 - 14:00)
    ("12:30-14:00", "LUNCH BREAK", "LUNCH BREAK", "LUNCH BREAK", "LUNCH BREAK", "LUNCH BREAK"),
    # Row 6: 14:00 - 17:00 (3 Continuous Slots Lab)
    ("Slots 5-7\n14:00-17:00", "CS302L Lab\nDr. Sharma (L1)", "[FREE]\nAvailable", "[FREE]\nAvailable", "CS302L Lab\nDr. Sharma (L1)", "[FREE]\nAvailable"),
    # Row 7: 17:00 - 18:00
    ("Slot 8\n17:00-18:00", "[FREE]\nAvailable", "[FREE]\nAvailable", "[FREE]\nAvailable", "[FREE]\nAvailable", "[FREE]\nAvailable")
]

# Style and Populate Table Cells
for r_idx, row in enumerate(table_data):
    for c_idx, cell_value in enumerate(row):
        cell = tbl.cell(r_idx, c_idx)
        cell.text = cell_value
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        
        # Row 0: Table Header
        if r_idx == 0:
            cell.fill.solid()
            cell.fill.fore_color.rgb = NAVY_DEEP
            p.font.size = Pt(8.5)
            p.font.bold = True
            p.font.color.rgb = WHITE
        # Row 5: Mandatory Lunch Break
        elif r_idx == 5:
            cell.fill.solid()
            cell.fill.fore_color.rgb = AMBER_BG
            p.font.size = Pt(8)
            p.font.bold = True
            p.font.color.rgb = AMBER_WARN
        # Time Column (Column 0)
        elif c_idx == 0:
            cell.fill.solid()
            cell.fill.fore_color.rgb = BG_CANVAS
            p.font.size = Pt(8)
            p.font.bold = True
            p.font.color.rgb = NAVY_DEEP
        # Occupied Course Slots
        elif "CS301" in cell_value or "CS303" in cell_value or "CS305" in cell_value:
            cell.fill.solid()
            cell.fill.fore_color.rgb = CYAN_LIGHT
            p.font.size = Pt(7.8)
            p.font.bold = True
            p.font.color.rgb = BLUE_PRIMARY
            if len(cell.text_frame.paragraphs) > 1:
                p2 = cell.text_frame.paragraphs[1]
                p2.font.size = Pt(7)
                p2.font.color.rgb = TEXT_MAIN
        # 3-Hour Lab Session
        elif "CS302L" in cell_value:
            cell.fill.solid()
            cell.fill.fore_color.rgb = RGBColor(238, 242, 255) # Light Indigo
            p.font.size = Pt(7.8)
            p.font.bold = True
            p.font.color.rgb = RGBColor(67, 56, 202) # Indigo text
            if len(cell.text_frame.paragraphs) > 1:
                p2 = cell.text_frame.paragraphs[1]
                p2.font.size = Pt(7)
                p2.font.color.rgb = TEXT_MAIN
        # Free Slots
        else:
            cell.fill.solid()
            cell.fill.fore_color.rgb = GREEN_BG
            p.font.size = Pt(7.5)
            p.font.color.rgb = GREEN_SUCCESS

# ==============================================================================
# SLIDE 6: TIMETABLE GENERATION & SCHEDULING WORKFLOW
# ==============================================================================
s6 = prs.slides.add_slide(blank_layout)
apply_canvas_background(s6)
add_header_banner(s6, 6, "Execution Pipeline", "Timetable Scheduling Workflow & Validation Lifecycle", 
                  "Step-by-step end-to-end pipeline from coordinator input to atomic database commit")

# 6 Sequential Step Cards (3x2 Grid)
steps_info = [
    ("Step 1: Offering Selection", "Coordinator selects Cohort (Sem 3 Sec A) and Course Offering. Fixed professor mapping (Dr. Sharma) is pre-loaded."),
    ("Step 2: Room & Slot Selection", "Coordinator chooses physical classroom/lab and targets (weekday, start_slot, duration)."),
    ("Step 3: Debounced Pre-Check", "Frontend debounces hover/drag, sending POST /api/timetable/validate or fetching availability matrix."),
    ("Step 4: Backend Constraint Sweep", "TimetableValidator verifies 11 hard rules: permissions, locks, bounds, lunch, prof/room/group clashes."),
    ("Step 5: Atomic Reservation Save", "TimetableReservationService initiates transaction.atomic(), writes scheduled_meeting & 3 reservation tables."),
    ("Step 6: Real-Time Sync & Audit", "Increments schedule revision, writes ScheduleChangeAudit JSON, and broadcasts WebSocket update to all peers.")
]

for idx, (st_name, st_desc) in enumerate(steps_info):
    col = idx % 3
    row = idx // 3
    c_left = Inches(0.8 + col * 3.95)
    c_top  = Inches(1.35 + row * 1.85)
    
    card = create_card_panel(s6, c_left, c_top, Inches(3.8), Inches(1.7), st_name, WHITE, BORDER_LIGHT, NAVY_DEEP, f"0{idx+1}")
    tb = s6.shapes.add_textbox(c_left + Inches(0.2), c_top + Inches(0.55), Inches(3.4), Inches(1.05))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.text = st_desc
    p.font.size = Pt(9.5)
    p.font.color.rgb = TEXT_MAIN

# Bottom Comparison Card: Frontend Responsibility vs Backend Responsibility
create_card_panel(s6, Inches(0.8), Inches(5.2), Inches(11.733), Inches(1.78), 
                  "Separation of Concerns: Frontend Experience vs Backend Authority", WHITE, BORDER_LIGHT, NAVY_DEEP)

# Left Sub-Box: Frontend Role
tb_cfe = s6.shapes.add_textbox(Inches(1.05), Inches(5.68), Inches(5.5), Inches(1.15))
tfcfe = tb_cfe.text_frame
tfcfe.word_wrap = True
tfcfe.margin_left = tfcfe.margin_top = tfcfe.margin_right = tfcfe.margin_bottom = 0
add_bullet_item(tfcfe, "Frontend Layer (UX & Immediate Feedback):", 
                "Local schedule matrix inspection, visual drag-and-drop feedback (Green = Free, Red = Conflict), debounced tooltips with conflict descriptions, and responsive placement previews.", pt_size=9.5, bold_color=CYAN_ACCENT)

# Right Sub-Box: Backend Role
tb_cbe = s6.shapes.add_textbox(Inches(6.8), Inches(5.68), Inches(5.5), Inches(1.15))
tfcbe = tb_cbe.text_frame
tfcbe.word_wrap = True
tfcbe.margin_left = tfcbe.margin_top = tfcbe.margin_right = tfcbe.margin_bottom = 0
add_bullet_item(tfcbe, "Backend Layer (Authoritative Correctness):", 
                "Strict single-source-of-truth validation, database row locking (select_for_update), composite unique constraints on reservations, and zero trust in client state.", pt_size=9.5, bold_color=BLUE_PRIMARY)

# ==============================================================================
# SLIDE 7: COLLISION DETECTION: CONCEPT AND TYPES
# ==============================================================================
s7 = prs.slides.add_slide(blank_layout)
apply_canvas_background(s7)
add_header_banner(s7, 7, "Collision Architecture", "Collision Detection: Core Concept & Conflict Taxonomies", 
                  "Comprehensive analysis of timetable collisions and structural conflict classifications")

# 3 Conflict Types (Cards)
types_data = [
    ("1. Faculty Collision (PROFESSOR_BUSY)", RED_ALERT, RED_BORDER, [
        ("Institutional Rule:", "A teacher cannot conduct two classes at the same time anywhere across the entire university."),
        ("Cross-Branch Scope:", "Applies institution-wide. If Dr. Sharma is booked in B.Tech CSE at Monday 09:30, an MCA coordinator attempting to book him is immediately blocked."),
        ("Multi-Slot Blocking:", "For a 3-hour lab (Slots 1-3), the professor is completely blocked for all 3 slots across all university departments.")
    ]),
    ("2. Classroom Collision (ROOM_BUSY)", AMBER_WARN, AMBER_BORDER, [
        ("Physical Constraint:", "The same physical facility cannot be allocated to concurrent classes during overlapping periods."),
        ("Room Compatibility:", "Specialized courses require specific facilities (e.g. Computer Labs require COMPUTER_LAB; theory requires CLASSROOM)."),
        ("Capacity Protection:", "A class of 60 students cannot be scheduled into a room with capacity of 40 students (CAPACITY_INSUFFICIENT).")
    ]),
    ("3. Student Collision (GROUP_BUSY)", BLUE_PRIMARY, BORDER_LIGHT, [
        ("Student Attendance:", "Students in the same cohort (e.g. Sem 3 Sec A) cannot attend concurrent classes or conflicting lectures."),
        ("Lab Batch Granularity:", "Cohort is partitioned into InstructionGroups (3A-L1, 3A-L2). Distinct lab groups can occupy different labs concurrently, but a theory lecture blocks all groups."),
        ("Overlapping Protection:", "Prevents scheduling elective courses or labs that overlap with mandatory cohort lectures.")
    ])
]

for idx, (title, color, border_col, bullets) in enumerate(types_data):
    card = create_card_panel(s7, Inches(0.8 + idx * 3.95), Inches(1.35), Inches(3.8), Inches(3.3), 
                             title, WHITE, border_col, color)
    tb = s7.shapes.add_textbox(Inches(1.0 + idx * 3.95), Inches(1.9), Inches(3.4), Inches(2.6))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    for b_prefix, b_text in bullets:
        add_bullet_item(tf, b_prefix, b_text, pt_size=9.2, bold_color=color, space_after=4)

# Bottom Card: Exact-Time vs Overlapping Multi-Slot Conflicts
create_card_panel(s7, Inches(0.8), Inches(4.8), Inches(11.733), Inches(2.18), 
                  "Exact-Time vs. Overlapping Multi-Slot Conflicts", NAVY_PANEL, NAVY_BORDER, WHITE)

tb_comp = s7.shapes.add_textbox(Inches(1.02), Inches(5.28), Inches(11.28), Inches(1.58))
tfcomp = tb_comp.text_frame
tfcomp.word_wrap = True
tfcomp.margin_left = tfcomp.margin_top = tfcomp.margin_right = tfcomp.margin_bottom = 0

add_bullet_item(tfcomp, "Exact-Time Conflict:", 
                "Occurs when two 1-hour meetings attempt to occupy the exact same slot (e.g. Monday Slot 1, 08:30–09:30) for the same professor or room.", 
                pt_size=9.5, bold_color=CYAN_ACCENT, body_color=WHITE, space_after=3)
add_bullet_item(tfcomp, "Overlapping-Time Conflict (Multi-Slot):", 
                "Occurs when a multi-hour class (e.g. 3-hour Lab spanning Slots 1, 2, 3) overlaps with any meeting occupying any slot in that range. For example, scheduling a theory lecture at Slot 2 collides with a Lab already occupying Slots 1–3.", 
                pt_size=9.5, bold_color=RED_ALERT, body_color=WHITE, space_after=3)
add_bullet_item(tfcomp, "Mathematical Range Detection:", 
                "System computes target_slots = list(range(start_slot, start_slot + duration_slots)) and evaluates non-overlap: NOT (end_1 < start_2 OR start_1 > end_2). Every discrete slot generates an independent atomic reservation record.", 
                pt_size=9.5, bold_color=CYAN_ACCENT, body_color=WHITE, space_after=3)

# ==============================================================================
# SLIDE 8: REAL-TIME COLLISION DETECTION: ACTUAL IMPLEMENTATION
# ==============================================================================
s8 = prs.slides.add_slide(blank_layout)
apply_canvas_background(s8)
add_header_banner(s8, 8, "Core Engine Implementation", "Real-Time Collision Detection: Implementation & Logic", 
                  "Deep-dive into TimetableValidator and TimetableReservationService source code")

# Left Column: Production Python Source Code Snippet
create_card_panel(s8, Inches(0.8), Inches(1.35), Inches(5.8), Inches(5.63), 
                  "Production Source Code: Collision & Reservation Engine", CODE_BG, CODE_BORDER, CYAN_ACCENT)

tb_cd = s8.shapes.add_textbox(Inches(0.95), Inches(1.85), Inches(5.5), Inches(4.95))
tfcd = tb_cd.text_frame
tfcd.word_wrap = True
tfcd.margin_left = tfcd.margin_top = tfcd.margin_right = tfcd.margin_bottom = 0
cp = tfcd.paragraphs[0]
cp.text = """# 1. Slot Range Computation & Lunch Protection
target_slots = list(range(start_slot, start_slot + duration_slots))
if start_slot <= 4 and (start_slot + duration_slots - 1) >= 5:
    conflicts.append({'type': 'LUNCH_CROSSING', 
                      'message': 'Cannot cross lunch break.'})

# 2. University-Wide Professor Collision Check
prof_res_qs = ProfessorSlotReservation.objects.filter(
    schedule_version=schedule_version,
    professor=teaching_assignment.professor,
    weekday=weekday, slot_no__in=target_slots
)
if exclude_meeting_id:
    prof_res_qs = prof_res_qs.exclude(scheduled_meeting_id=exclude_meeting_id)
for res in prof_res_qs:
    conflicts.append({'type': 'PROFESSOR_BUSY', 'slot': res.slot_no})

# 3. Atomic Database Slot Reservation & Race-Condition Lock
try:
    with transaction.atomic():
        # Insert ScheduledMeeting ...
        for s in target_slots:
            ProfessorSlotReservation.objects.create(
                schedule_version=schedule_version,
                professor=prof, weekday=weekday, slot_no=s,
                scheduled_meeting=meeting
            )
            RoomSlotReservation.objects.create(
                schedule_version=schedule_version,
                room=room, weekday=weekday, slot_no=s,
                scheduled_meeting=meeting
            )
except IntegrityError as exc:
    # Composite unique key collision caught at DB level
    raise ConflictException(detail='Concurrent slot collision!') # HTTP 409"""
cp.font.size = Pt(8.2)
cp.font.name = 'Consolas'
cp.font.color.rgb = CODE_TEXT

# Right Column: Technical Logic & Validation Sequence
create_card_panel(s8, Inches(6.8), Inches(1.35), Inches(5.733), Inches(5.63), 
                  "Technical Logic & Validation Sequence", WHITE, BORDER_LIGHT, NAVY_DEEP)

tb_sq = s8.shapes.add_textbox(Inches(7.02), Inches(1.85), Inches(5.28), Inches(4.95))
tfsq = tb_sq.text_frame
tfsq.word_wrap = True
tfsq.margin_left = tfsq.margin_top = tfsq.margin_right = tfsq.margin_bottom = 0

add_bullet_item(tfsq, "1. Target Slot Computation:", 
                "Generates affected slot numbers [start..start+dur-1]. Rejects invalid bounds (<1 or >8).", pt_size=9.5, space_after=4)
add_bullet_item(tfsq, "2. Institutional Lunch Protection:", 
                "Blocks classes crossing from morning (slots 1..4) to afternoon (slots 5..8) across the 12:30–14:00 boundary.", pt_size=9.5, space_after=4)
add_bullet_item(tfsq, "3. Lab Start Slot Restrictions:", 
                "Enforces that 3-hour labs must start only at slots 1 (08:30), 2 (09:30), 5 (14:00), or 6 (15:00).", pt_size=9.5, space_after=4)
add_bullet_item(tfsq, "4. Multi-Entity Collision Queries:", 
                "Simultaneously queries ProfessorSlotReservation, RoomSlotReservation, and GroupSlotReservation for slot_no__in=target_slots.", pt_size=9.5, space_after=4)
add_bullet_item(tfsq, "5. Capacity & Type Compatibility:", 
                "Validates that room.capacity >= total_students and that lab courses are placed strictly in compatible laboratory types.", pt_size=9.5, space_after=4)
add_bullet_item(tfsq, "6. Database Constraint Enforcement:", 
                "Even if two coordinators bypass UI or act simultaneously, MySQL UNIQUE KEY raises IntegrityError, triggering an immediate HTTP 409 Conflict rollback.", pt_size=9.5, bold_color=RED_ALERT, space_after=4)
add_bullet_item(tfsq, "7. Real-Time WebSocket Notification:", 
                "Upon successful commit, Channels broadcasts meeting.created event with updated revision counter to all connected coordinators.", pt_size=9.5, bold_color=GREEN_SUCCESS, space_after=4)

# ==============================================================================
# SLIDE 9: PRACTICAL SCENARIO & CONFLICT WALKTHROUGH
# ==============================================================================
s9 = prs.slides.add_slide(blank_layout)
apply_canvas_background(s9)
add_header_banner(s9, 9, "Scenario Analysis", "Collision Detection: Practical Scenarios & Walkthrough", 
                  "Step-by-step demonstration of conflict detection, prevention, and response handling")

# 4 Cards in 2x2 Grid
w_grid = Inches(5.7)
h_grid = Inches(2.7)

# Top-Left: Initial State
create_card_panel(s9, Inches(0.8), Inches(1.35), w_grid, h_grid, 
                  "Scenario Initial State (Existing Schedule)", WHITE, BORDER_LIGHT, NAVY_DEEP, "Initial State")
tb_s1 = s9.shapes.add_textbox(Inches(1.02), Inches(1.8), Inches(5.26), Inches(2.1))
tfs1 = tb_s1.text_frame
tfs1.word_wrap = True
tfs1.margin_left = tfs1.margin_top = tfs1.margin_right = tfs1.margin_bottom = 0
p_s1 = tfs1.paragraphs[0]
p_s1.text = """Existing Timetable State (Monday):
Slot 1 (08:30 - 09:30):
 • Course: CS301 (Database Management Systems)
 • Faculty: Dr. Sharma (Computer Science)
 • Room: Room 101 (Classroom, Cap: 60)
 • Cohort: B.Tech CSE Sem 3 Sec A (60 students)

Database State:
 • ProfessorSlotReservation: (ver=1, prof=Dr. Sharma, day=1, slot=1)
 • RoomSlotReservation: (ver=1, room=Room 101, day=1, slot=1)
 • GroupSlotReservation: (ver=1, group=All Cohort, day=1, slot=1)"""
p_s1.font.size = Pt(8.8)
p_s1.font.name = 'Consolas'
p_s1.font.color.rgb = TEXT_MAIN

# Top-Right: Conflicting Attempt
create_card_panel(s9, Inches(6.8), Inches(1.35), w_grid, h_grid, 
                  "Conflicting Scheduling Attempt", WHITE, RED_BORDER, RED_ALERT, "Conflict Trigger")
tb_s2 = s9.shapes.add_textbox(Inches(7.02), Inches(1.8), Inches(5.26), Inches(2.1))
tfs2 = tb_s2.text_frame
tfs2.word_wrap = True
tfs2.margin_left = tfs2.margin_top = tfs2.margin_right = tfs2.margin_bottom = 0
p_s2 = tfs2.paragraphs[0]
p_s2.text = """Coordinator Scheduling Attempt (Monday):
Action: Schedule CS302L (DBMS Lab - 3 Hours)
 • Faculty: Dr. Sharma (Same Professor)
 • Requested Slot: Slot 1 (Starts at 08:30, Spans Slots 1, 2, 3)
 • Requested Room: Lab 1 (Computer Lab)

Conflict Detected:
 • Overlap Target: Slots 1, 2, 3
 • Faculty Clash: Dr. Sharma is already scheduled at Slot 1!
 • Result: Immediate Conflict Detected by Backend."""
p_s2.font.size = Pt(8.8)
p_s2.font.name = 'Consolas'
p_s2.font.color.rgb = RED_ALERT

# Bottom-Left: Backend API Response
create_card_panel(s9, Inches(0.8), Inches(4.25), w_grid, h_grid, 
                  "Authoritative Backend Response Payload", CODE_BG, CODE_BORDER, CYAN_ACCENT, "HTTP 409")
tb_s3 = s9.shapes.add_textbox(Inches(0.95), Inches(4.7), Inches(5.4), Inches(2.1))
tfs3 = tb_s3.text_frame
tfs3.word_wrap = True
tfs3.margin_left = tfs3.margin_top = tfs3.margin_right = tfs3.margin_bottom = 0
p_s3 = tfs3.paragraphs[0]
p_s3.text = """HTTP/1.1 409 Conflict  (or 200 OK with allowed: false)
Content-Type: application/json

{
  "allowed": false,
  "conflicts": [
    {
      "type": "PROFESSOR_BUSY",
      "slot": 1,
      "message": "Professor Dr. Sharma is already scheduled at this slot."
    }
  ],
  "warnings": []
}"""
p_s3.font.size = Pt(9)
p_s3.font.name = 'Consolas'
p_s3.font.color.rgb = CODE_TEXT

# Bottom-Right: Final Valid Resolution
create_card_panel(s9, Inches(6.8), Inches(4.25), w_grid, h_grid, 
                  "Final Valid Timetable Resolution", WHITE, GREEN_BORDER, GREEN_SUCCESS, "Resolved")
tb_s4 = s9.shapes.add_textbox(Inches(7.02), Inches(4.7), Inches(5.26), Inches(2.1))
tfs4 = tb_s4.text_frame
tfs4.word_wrap = True
tfs4.margin_left = tfs4.margin_top = tfs4.margin_right = tfs4.margin_bottom = 0
add_bullet_item(tfs4, "Conflict Resolution Action:", 
                "Coordinator moves DBMS Lab to Monday Afternoon: Slot 5 (14:00–17:00, Slots 5, 6, 7) in Lab 1.", pt_size=9.5, bold_color=GREEN_SUCCESS, space_after=3)
add_bullet_item(tfs4, "Validation Sweep:", 
                "Dr. Sharma is free at Slots 5, 6, 7; Lab 1 is free; student group 3A-L1 is free.", pt_size=9.5, bold_color=GREEN_SUCCESS, space_after=3)
add_bullet_item(tfs4, "Atomic Commit (HTTP 201 Created):", 
                "Inserts ScheduledMeeting and 3 reservation rows for each slot in ProfessorSlotReservation, RoomSlotReservation, and GroupSlotReservation.", pt_size=9.5, bold_color=GREEN_SUCCESS, space_after=3)
add_bullet_item(tfs4, "Guaranteed Consistency:", 
                "Both classes coexist without overlap. The timetable remains 100% mathematically consistent.", pt_size=9.5, bold_color=GREEN_SUCCESS, space_after=3)

# ==============================================================================
# SLIDE 10: TIMETABLE APPROVAL WORKFLOW
# ==============================================================================
s10 = prs.slides.add_slide(blank_layout)
apply_canvas_background(s10)
add_header_banner(s10, 10, "Governance & Approval", "Timetable Approval Workflow & Version Lifecycle", 
                  "Structured state transitions, role permissions, pre-publication validation sweeps, and edit locks")

# 4 Top Lifecycle Stage Cards
st_w = Inches(2.78)
st_gap = Inches(0.19)
states_data = [
    ("1. DRAFT STATUS", "Branch Coordinators create and edit meetings for assigned branches. Revisions increment on every atomic modification.", CYAN_ACCENT),
    ("2. UNDER_REVIEW", "Coordinator or Admin locks draft and submits for review. Coordinators can no longer edit; administrators review.", AMBER_WARN),
    ("3. PRE-PUBLISH SWEEP", "Automated full_sweep_validation() evaluates all scheduled meetings across all branches. Requires 0 unresolved conflicts.", BLUE_PRIMARY),
    ("4. PUBLISHED / ARCHIVED", "Super Admin publishes schedule. Previous published version automatically transitions to ARCHIVED. Read-only lock enforced.", GREEN_SUCCESS)
]

for idx, (st_t, st_d, st_col) in enumerate(states_data):
    c_x = Inches(0.8) + idx * (st_w + st_gap)
    card = create_card_panel(s10, c_x, Inches(1.35), st_w, Inches(2.2), st_t, WHITE, BORDER_LIGHT, st_col)
    tb = s10.shapes.add_textbox(c_x + Inches(0.18), Inches(1.85), st_w - Inches(0.36), Inches(1.6))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.text = st_d
    p.font.size = Pt(9.5)
    p.font.color.rgb = TEXT_MAIN

# Connecting Arrows between States
for arr_x in [Inches(3.63), Inches(6.6), Inches(9.57)]:
    arr = s10.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, arr_x, Inches(2.3), Inches(0.15), Inches(0.2))
    arr.fill.solid()
    arr.fill.fore_color.rgb = CYAN_ACCENT
    arr.line.color.rgb = CYAN_ACCENT

# Bottom Left: Governance Policies & Edit-Lock Rules
create_card_panel(s10, Inches(0.8), Inches(3.75), Inches(5.7), Inches(3.25), 
                  "Governance Policies & Immutability Rules", WHITE, BORDER_LIGHT, NAVY_DEEP)
tb_gov = s10.shapes.add_textbox(Inches(1.02), Inches(4.2), Inches(5.26), Inches(2.65))
tfg = tb_gov.text_frame
tfg.word_wrap = True
tfg.margin_left = tfg.margin_top = tfg.margin_right = tfg.margin_bottom = 0

add_bullet_item(tfg, "Role-Based State Permissions:", 
                "Branch Coordinators can create drafts and trigger submit_review(). Only Super Administrators can publish, unpublish, or send_back to draft.", pt_size=9.5, space_after=3)
add_bullet_item(tfg, "Immutability & Edit Locking:", 
                "When status is PUBLISHED, the validator strictly rejects any modification with VERSION_LOCKED. Direct in-place mutation is prohibited.", pt_size=9.5, space_after=3)
add_bullet_item(tfg, "Rejection & Reapproval Workflow:", 
                "If an administrator finds issues, send_back() transitions version back to DRAFT with an audit-logged rejection reason for coordinator revision.", pt_size=9.5, space_after=3)
add_bullet_item(tfg, "Emergency Rollback (Unpublish):", 
                "Super Admin can unpublish an active schedule back to DRAFT if emergency institutional rescheduling is required.", pt_size=9.5, space_after=3)

# Bottom Right: Execution Methods & Service Code
create_card_panel(s10, Inches(6.8), Inches(3.75), Inches(5.733), Inches(3.25), 
                  "Lifecycle Service Implementation & Endpoints", CODE_BG, CODE_BORDER, CYAN_ACCENT)
tb_api = s10.shapes.add_textbox(Inches(6.98), Inches(4.2), Inches(5.35), Inches(2.65))
tfap = tb_api.text_frame
tfap.word_wrap = True
tfap.margin_left = tfap.margin_top = tfap.margin_right = tfap.margin_bottom = 0
ap = tfap.paragraphs[0]
ap.text = """# TimetablePublicationService Execution Methods:
• POST /api/timetable/versions/{id}/submit-review
  -> Transitions DRAFT -> UNDER_REVIEW; locks coordinator edits.

• POST /api/timetable/versions/{id}/send-back
  -> Admin rejects with reason; transitions back to DRAFT.

• GET  /api/timetable/versions/{id}/validate-sweep
  -> Evaluates all meetings. If len(conflicts) > 0, publish blocked.

• POST /api/timetable/versions/{id}/publish
  -> Validates 0 conflicts; archives previous term versions;
     transitions to PUBLISHED; broadcasts 'schedule.published'.

• POST /api/timetable/versions/{id}/unpublish
  -> Transitions PUBLISHED -> DRAFT for emergency modifications."""
ap.font.size = Pt(8.5)
ap.font.name = 'Consolas'
ap.font.color.rgb = CODE_TEXT

# ==============================================================================
# SLIDE 11: IMPLEMENTATION HIGHLIGHTS AND TESTING
# ==============================================================================
s11 = prs.slides.add_slide(blank_layout)
apply_canvas_background(s11)
add_header_banner(s11, 11, "Verification & Quality", "Implementation Highlights & Automated Test Suite", 
                  "Comprehensive testing verification across unit, constraint, integration, and concurrency scenarios")

# Left Column: Implementation Milestones
create_card_panel(s11, Inches(0.8), Inches(1.35), Inches(5.7), Inches(5.63), 
                  "Architectural Implementation Milestones", WHITE, BORDER_LIGHT, NAVY_DEEP, "Architecture")
tb_ml = s11.shapes.add_textbox(Inches(1.02), Inches(1.85), Inches(5.26), Inches(4.95))
tfml = tb_ml.text_frame
tfml.word_wrap = True
tfml.margin_left = tfml.margin_top = tfml.margin_right = tfml.margin_bottom = 0

add_bullet_item(tfml, "Authoritative Services Architecture:", 
                "Decoupled business logic into TimetableValidator, TimetableReservationService, and TimetablePublicationService, ensuring zero logic leak into views or UI.", pt_size=9.5, space_after=4)
add_bullet_item(tfml, "Atomic Reservation Concurrency:", 
                "Utilized select_for_update() and transaction.atomic() to ensure race-condition immunity against simultaneous multi-user saves.", pt_size=9.5, space_after=4)
add_bullet_item(tfml, "WebSockets & Revision Counters:", 
                "Integrated Django Channels and Redis to push real-time meeting updates, conflict notices, and monotonic revision increments.", pt_size=9.5, space_after=4)
add_bullet_item(tfml, "OR-Tools CP-SAT Optimizer:", 
                "Implemented automated scheduling engine evaluating hard and soft constraints, computing quality scores (0-100), and staging proposals.", pt_size=9.5, space_after=4)
add_bullet_item(tfml, "Role-Based Security & Audit Logs:", 
                "Branch-scoped permissions and JSON-based change audits capturing user, before_state, and after_state for all operations.", pt_size=9.5, space_after=4)

# Right Column: Verified Test Cases Matrix
create_card_panel(s11, Inches(6.8), Inches(1.35), Inches(5.733), Inches(5.63), 
                  "Verified Test Cases & Empirical Results", WHITE, GREEN_BORDER, GREEN_SUCCESS, "Test Matrix")
tb_tc = s11.shapes.add_textbox(Inches(7.02), Inches(1.85), Inches(5.28), Inches(4.95))
tftc = tb_tc.text_frame
tftc.word_wrap = True
tftc.margin_left = tftc.margin_top = tftc.margin_right = tftc.margin_bottom = 0

add_bullet_item(tftc, "Test Case 1 (Free Slot Validation):", 
                "POST /api/timetable/validate for available slot -> returns HTTP 200 OK, allowed: true, 0 conflicts. [PASSED]", pt_size=9, bold_color=GREEN_SUCCESS, space_after=3)
add_bullet_item(tftc, "Test Case 2 (Faculty Collision):", 
                "Attempting to schedule occupied professor -> returns allowed: false with PROFESSOR_BUSY conflict. [PASSED]", pt_size=9, bold_color=GREEN_SUCCESS, space_after=3)
add_bullet_item(tftc, "Test Case 3 (Lunch Crossing Block):", 
                "Scheduling meeting across slots 4 to 5 (12:30–14:00) -> returns LUNCH_CROSSING rejection. [PASSED]", pt_size=9, bold_color=GREEN_SUCCESS, space_after=3)
add_bullet_item(tftc, "Test Case 4 (Atomic Reservation Insert):", 
                "Saving meeting creates rows in ProfessorSlotReservation, RoomSlotReservation, GroupSlotReservation. [PASSED]", pt_size=9, bold_color=GREEN_SUCCESS, space_after=3)
add_bullet_item(tftc, "Test Case 5 (Concurrent Save 409 Conflict):", 
                "Simultaneous booking triggers MySQL unique constraint -> raises ConflictException (HTTP 409 Conflict). [PASSED]", pt_size=9, bold_color=GREEN_SUCCESS, space_after=3)
add_bullet_item(tftc, "Test Case 6 (Pre-Publication Sweep):", 
                "Publishing with unresolved clashes returns HTTP 422 Unprocessable Entity; publishing clean version succeeds. [PASSED]", pt_size=9, bold_color=GREEN_SUCCESS, space_after=3)
add_bullet_item(tftc, "Test Case 7 (Rejection & Rollback):", 
                "send_back_to_draft() successfully returns Under Review schedule to Draft with audit reason logged. [PASSED]", pt_size=9, bold_color=GREEN_SUCCESS, space_after=3)

# ==============================================================================
# SLIDE 12: CONCLUSION AND FUTURE SCOPE
# ==============================================================================
s12 = prs.slides.add_slide(blank_layout)
apply_canvas_background(s12, NAVY_DEEP)

# Geometric Decorative Accents
acc_s12 = s12.shapes.add_shape(MSO_SHAPE.RIGHT_TRIANGLE, Inches(0), Inches(0), Inches(3.5), Inches(7.5))
acc_s12.fill.solid()
acc_s12.fill.fore_color.rgb = NAVY_PANEL
acc_s12.line.color.rgb = NAVY_PANEL

# Header Box
tb_c = s12.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.733), Inches(1.1))
tfc_h = tb_c.text_frame
tfc_h.word_wrap = True
hp1 = tfc_h.paragraphs[0]
hp1.text = "PROJECT SUMMARY & ROADMAP"
hp1.font.size = Pt(11)
hp1.font.bold = True
hp1.font.color.rgb = CYAN_ACCENT
hp2 = tfc_h.add_paragraph()
hp2.text = "Conclusion & Realistic Future Enhancements"
hp2.font.size = Pt(24)
hp2.font.bold = True
hp2.font.color.rgb = WHITE

# Left Card: Summary of Accomplishments
create_card_panel(s12, Inches(0.8), Inches(1.65), Inches(5.7), Inches(4.5), 
                  "Summary of Accomplishments", NAVY_PANEL, NAVY_BORDER, CYAN_ACCENT)
tb_sm = s12.shapes.add_textbox(Inches(1.02), Inches(2.15), Inches(5.26), Inches(3.8))
tfsm = tb_sm.text_frame
tfsm.word_wrap = True
tfsm.margin_left = tfsm.margin_top = tfsm.margin_right = tfsm.margin_bottom = 0

add_bullet_item(tfsm, "Guaranteed Conflict Elimination:", 
                "Eliminated timetable clashes through database-enforced atomic reservations across professors, rooms, and cohorts.", pt_size=10, bold_color=CYAN_ACCENT, body_color=WHITE, space_after=4)
add_bullet_item(tfsm, "Institutional Policy Compliance:", 
                "Strictly enforced 12:30–14:00 lunch break isolation, 3-hour lab continuity, capacity constraints, and contact hours.", pt_size=10, bold_color=CYAN_ACCENT, body_color=WHITE, space_after=4)
add_bullet_item(tfsm, "Robust Approval & Governance:", 
                "Engineered formal Draft -> Review -> Publish lifecycle with automated full-sweep validation and full audit logging.", pt_size=10, bold_color=CYAN_ACCENT, body_color=WHITE, space_after=4)
add_bullet_item(tfsm, "Real-Time Collaborative UX:", 
                "Delivered responsive React frontend with WebSocket revision synchronization and immediate drag-and-drop conflict feedback.", pt_size=10, bold_color=CYAN_ACCENT, body_color=WHITE, space_after=4)

# Right Card: Realistic Future Improvements
create_card_panel(s12, Inches(6.8), Inches(1.65), Inches(5.733), Inches(4.5), 
                  "Realistic Future Enhancements", NAVY_PANEL, NAVY_BORDER, CYAN_ACCENT)
tb_ft = s12.shapes.add_textbox(Inches(7.02), Inches(2.15), Inches(5.28), Inches(3.8))
tfft = tb_ft.text_frame
tfft.word_wrap = True
tfft.margin_left = tfft.margin_top = tfft.margin_right = tfft.margin_bottom = 0

add_bullet_item(tfft, "Dynamic Substitution Engine:", 
                "Automated real-time substitute faculty recommendation when an assigned professor files approved medical/personal leave.", pt_size=10, bold_color=CYAN_ACCENT, body_color=WHITE, space_after=4)
add_bullet_item(tfft, "Student Elective Clashing Matrix:", 
                "Integration of student elective choice distributions to automatically prevent cross-elective clashing for enrolled students.", pt_size=10, bold_color=CYAN_ACCENT, body_color=WHITE, space_after=4)
add_bullet_item(tfft, "Mobile Progressive Web App (PWA):", 
                "Role-specific responsive mobile views for faculty and students with real-time class schedule change push notifications.", pt_size=10, bold_color=CYAN_ACCENT, body_color=WHITE, space_after=4)
add_bullet_item(tfft, "Room Utilization Analytics:", 
                "Institutional heatmaps evaluating weekly room occupancy rates and energy-efficient classroom consolidation.", pt_size=10, bold_color=CYAN_ACCENT, body_color=WHITE, space_after=4)

# Bottom Thank You & Q&A Banner
c_ty = s12.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(6.35), Inches(11.733), Inches(0.75))
c_ty.fill.solid()
c_ty.fill.fore_color.rgb = BLUE_PRIMARY
c_ty.line.color.rgb = BLUE_PRIMARY
ty_tf = c_ty.text_frame
ty_tf.vertical_anchor = MSO_ANCHOR.MIDDLE
ty_p = ty_tf.paragraphs[0]
ty_p.text = "THANK YOU!  |  QUESTIONS & DISCUSSION INVITED"
ty_p.font.size = Pt(13)
ty_p.font.bold = True
ty_p.font.color.rgb = WHITE
ty_p.alignment = PP_ALIGN.CENTER

# Save presentation
output_path = "smart_timetable_presentation.pptx"
prs.save(output_path)
print(f"Presentation v2 successfully generated and saved to {output_path}")
