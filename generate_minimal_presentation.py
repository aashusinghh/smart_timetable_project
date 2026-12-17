import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor

# ==============================================================================
# MINIMAL ACADEMIC COLOR PALETTE
# ==============================================================================
COLOR_WHITE         = RGBColor(255, 255, 255) # Pure White Canvas
COLOR_PANEL_BG      = RGBColor(248, 250, 252) # Clean subtle panel (#F8FAFC)
COLOR_BORDER        = RGBColor(203, 213, 225) # Subtle border (#CBD5E1)
COLOR_DIVIDER       = RGBColor(226, 232, 240) # Divider line (#E2E8F0)

# Typography Colors
COLOR_NAVY          = RGBColor(15, 35, 60)    # Dark Navy for slide titles (#0F233C)
COLOR_TEXT_MAIN     = RGBColor(30, 41, 59)    # Dark Slate for body text (#1E293B)
COLOR_TEXT_MUTED    = RGBColor(100, 116, 139) # Neutral gray for subtitles (#64748B)

# High-Contrast Semantic Colors
COLOR_BLUE          = RGBColor(29, 78, 216)   # Academic Royal Blue (#1D4ED8)
COLOR_RED           = RGBColor(190, 18, 60)   # Academic Crimson for conflicts (#BE123C)
COLOR_GREEN         = RGBColor(21, 128, 61)   # Academic Forest Green for valid (#15803D)
COLOR_AMBER         = RGBColor(180, 83, 9)    # Warm Amber for lunch break (#B45309)

# Table & Status Tints
COLOR_TINT_BLUE     = RGBColor(239, 246, 255) # Soft Blue (#EFF6FF)
COLOR_TINT_GREEN    = RGBColor(240, 253, 244) # Soft Green (#F0FDF4)
COLOR_TINT_AMBER    = RGBColor(254, 243, 199) # Soft Amber (#FEF3C7)
COLOR_TINT_RED      = RGBColor(255, 241, 242) # Soft Red (#FFF1F2)

# Code Snippet Box
COLOR_CODE_BG       = RGBColor(15, 23, 42)    # Dark Navy Code BG
COLOR_CODE_TEXT     = RGBColor(241, 245, 249) # Light Monospace Text

FONT_FAMILY         = "Calibri"
FONT_CODE           = "Consolas"

SLIDE_WIDTH  = Inches(13.333)
SLIDE_HEIGHT = Inches(7.500)

prs = Presentation()
prs.slide_width  = SLIDE_WIDTH
prs.slide_height = SLIDE_HEIGHT
blank_layout = prs.slide_layouts[6]

# ==============================================================================
# HELPER FUNCTIONS: MINIMAL, CLEAN LAYOUTS
# ==============================================================================
def add_minimal_header(slide, slide_num, title, subtitle=None):
    """Clean, white, minimal header without bulky decorative banners."""
    # Main Slide Title (28 pt bold dark navy)
    tb = slide.shapes.add_textbox(Inches(0.8), Inches(0.38), Inches(10.5), Inches(0.55))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = FONT_FAMILY
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = COLOR_NAVY

    # Subtitle / Category (13.5 pt muted)
    if subtitle:
        tb_sub = slide.shapes.add_textbox(Inches(0.8), Inches(0.96), Inches(10.5), Inches(0.32))
        tf_sub = tb_sub.text_frame
        tf_sub.word_wrap = True
        tf_sub.margin_left = tf_sub.margin_top = tf_sub.margin_right = tf_sub.margin_bottom = 0
        p_sub = tf_sub.paragraphs[0]
        p_sub.text = subtitle
        p_sub.font.name = FONT_FAMILY
        p_sub.font.size = Pt(13.5)
        p_sub.font.color.rgb = COLOR_TEXT_MUTED

    # Slide Number at Top-Right
    num_box = slide.shapes.add_textbox(Inches(11.333), Inches(0.40), Inches(1.2), Inches(0.4))
    ntf = num_box.text_frame
    ntf.margin_left = ntf.margin_top = ntf.margin_right = ntf.margin_bottom = 0
    np = ntf.paragraphs[0]
    np.text = f"Slide {slide_num} of 12"
    np.font.name = FONT_FAMILY
    np.font.size = Pt(13)
    np.font.bold = True
    np.font.color.rgb = COLOR_TEXT_MUTED
    np.alignment = PP_ALIGN.RIGHT

    # Thin Minimal Divider Line
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.35), Inches(11.733), Inches(0.015))
    line.fill.solid()
    line.fill.fore_color.rgb = COLOR_DIVIDER
    line.line.color.rgb = COLOR_DIVIDER

    add_minimal_footer(slide)

def add_minimal_footer(slide):
    """Clean academic footer."""
    tb = slide.shapes.add_textbox(Inches(0.8), Inches(7.12), Inches(11.733), Inches(0.28))
    tf = tb.text_frame
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.text = "Smart Timetable Management System | Academic Project Presentation | Master of Computer Applications (MCA)"
    p.font.name = FONT_FAMILY
    p.font.size = Pt(10)
    p.font.color.rgb = COLOR_TEXT_MUTED

def create_rect_panel(slide, left, top, width, height, title=None, fill_color=COLOR_PANEL_BG, border_color=COLOR_BORDER, title_color=COLOR_NAVY):
    """Creates a clean rectangular section with subtle borders (NO rounded cards)."""
    rect = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    rect.fill.solid()
    rect.fill.fore_color.rgb = fill_color
    rect.line.color.rgb = border_color
    rect.line.width = Pt(1)

    if title:
        header_tb = slide.shapes.add_textbox(left + Inches(0.22), top + Inches(0.16), width - Inches(0.44), Inches(0.38))
        htf = header_tb.text_frame
        htf.margin_left = htf.margin_top = htf.margin_right = htf.margin_bottom = 0
        hp = htf.paragraphs[0]
        hp.text = title
        hp.font.name = FONT_FAMILY
        hp.font.size = Pt(18)
        hp.font.bold = True
        hp.font.color.rgb = title_color
    return rect

def add_bullet_text(tf, bold_prefix, text_body, pt_size=14, bold_color=COLOR_BLUE, body_color=COLOR_TEXT_MAIN, space_after=6):
    """Appends an elegantly formatted bullet point with bold lead-in."""
    p = tf.add_paragraph()
    p.font.name = FONT_FAMILY
    p.font.size = Pt(pt_size)
    p.space_after = Pt(space_after)

    r_bold = p.add_run()
    r_bold.text = bold_prefix + " "
    r_bold.font.bold = True
    r_bold.font.color.rgb = bold_color

    r_body = p.add_run()
    r_body.text = text_body
    r_body.font.bold = False
    r_body.font.color.rgb = body_color

def add_solid_arrow(slide, shape_type, left, top, width, height, color):
    arr = slide.shapes.add_shape(shape_type, left, top, width, height)
    arr.fill.solid()
    arr.fill.fore_color.rgb = color
    arr.line.color.rgb = color
    return arr

# ==============================================================================
# SLIDE 1: TITLE SLIDE (MINIMAL ACADEMIC FORMAL)
# ==============================================================================
s1 = prs.slides.add_slide(blank_layout)

# Category
tb_ctx = s1.shapes.add_textbox(Inches(0.8), Inches(0.8), Inches(11.733), Inches(0.4))
tf_ctx = tb_ctx.text_frame
p_ctx = tf_ctx.paragraphs[0]
p_ctx.text = "FINAL YEAR MAJOR PROJECT PRESENTATION | MASTER OF COMPUTER APPLICATIONS (MCA)"
p_ctx.font.name = FONT_FAMILY
p_ctx.font.size = Pt(14)
p_ctx.font.bold = True
p_ctx.font.color.rgb = COLOR_BLUE

# Title
tb_t1 = s1.shapes.add_textbox(Inches(0.8), Inches(1.3), Inches(11.733), Inches(1.05))
tf_t1 = tb_t1.text_frame
p_t1 = tf_t1.paragraphs[0]
p_t1.text = "Smart Timetable Management System"
p_t1.font.name = FONT_FAMILY
p_t1.font.size = Pt(38)
p_t1.font.bold = True
p_t1.font.color.rgb = COLOR_NAVY

# Subtitle
tb_sub1 = s1.shapes.add_textbox(Inches(0.8), Inches(2.4), Inches(11.733), Inches(0.65))
tf_sub1 = tb_sub1.text_frame
p_sub1 = tf_sub1.paragraphs[0]
p_sub1.text = "An Enterprise Platform with Real-Time Collision Detection, Database-Enforced Slot Reservations, and Approval Workflow"
p_sub1.font.name = FONT_FAMILY
p_sub1.font.size = Pt(16.5)
p_sub1.font.color.rgb = COLOR_TEXT_MUTED

# Divider
div1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(3.2), Inches(11.733), Inches(0.02))
div1.fill.solid()
div1.fill.fore_color.rgb = COLOR_BLUE
div1.line.color.rgb = COLOR_BLUE

# 3 Focus Boxes (Refined & Concise)
focus_boxes = [
    ("Core Focus 1: Timetable Management", 
     "Centralized scheduling across departments enforcing contact rules (3/4-credit theory, 2-credit labs, lunch isolation).", COLOR_BLUE),
    ("Core Focus 2: Collision Detection", 
     "Real-time prevention of faculty double-booking, room overlap, and cohort clashes enforced via MySQL atomic unique locks.", COLOR_RED),
    ("Core Focus 3: Approval Workflow", 
     "Structured Draft -> Review -> Publish lifecycle with automated pre-publication sweeps and immutable published locks.", COLOR_GREEN)
]

for i, (b_title, b_desc, b_color) in enumerate(focus_boxes):
    rect = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8 + i * 3.98), Inches(3.55), Inches(3.77), Inches(2.3))
    rect.fill.solid()
    rect.fill.fore_color.rgb = COLOR_PANEL_BG
    rect.line.color.rgb = COLOR_BORDER
    rect.line.width = Pt(1)

    tb = s1.shapes.add_textbox(Inches(0.95 + i * 3.98), Inches(3.75), Inches(3.47), Inches(1.9))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p1 = tf.paragraphs[0]
    p1.text = b_title
    p1.font.name = FONT_FAMILY
    p1.font.size = Pt(15.5)
    p1.font.bold = True
    p1.font.color.rgb = b_color
    p1.space_after = Pt(8)

    p2 = tf.add_paragraph()
    p2.text = b_desc
    p2.font.name = FONT_FAMILY
    p2.font.size = Pt(13.5)
    p2.font.color.rgb = COLOR_TEXT_MAIN

# Bottom Metadata
tb_meta = s1.shapes.add_textbox(Inches(0.8), Inches(6.25), Inches(11.733), Inches(0.7))
tf_meta = tb_meta.text_frame
p_m1 = tf_meta.paragraphs[0]
p_m1.text = "Technologies: Python 3.12 | Django 5.x REST Framework | MySQL 8.x InnoDB | Redis & Channels WebSockets | React 18 & TypeScript"
p_m1.font.name = FONT_FAMILY
p_m1.font.size = Pt(12.5)
p_m1.font.bold = True
p_m1.font.color.rgb = COLOR_NAVY
p_m2 = tf_meta.add_paragraph()
p_m2.text = "Project Evaluation: Department Project Committee & External Examiner"
p_m2.font.name = FONT_FAMILY
p_m2.font.size = Pt(12)
p_m2.font.color.rgb = COLOR_TEXT_MUTED

# ==============================================================================
# SLIDE 2: PROBLEM STATEMENT & PROJECT OBJECTIVES
# ==============================================================================
s2 = prs.slides.add_slide(blank_layout)
add_minimal_header(s2, 2, "Problem Statement & Project Objectives", 
                   "Overcoming manual scheduling challenges through authoritative automated validation")

# Left Column: Problems (Shortened by ~20%, Punchy, 14.5 pt)
create_rect_panel(s2, Inches(0.8), Inches(1.55), Inches(5.7), Inches(5.35), 
                  "Challenges of Manual Scheduling", COLOR_PANEL_BG, COLOR_BORDER, COLOR_RED)
tb_p2 = s2.shapes.add_textbox(Inches(1.05), Inches(2.12), Inches(5.2), Inches(4.55))
tf_p2 = tb_p2.text_frame
tf_p2.word_wrap = True
tf_p2.margin_left = tf_p2.margin_top = tf_p2.margin_right = tf_p2.margin_bottom = 0

add_bullet_text(tf_p2, "Faculty Double-Booking:", 
                "Teachers shared across branches are frequently scheduled concurrently due to disconnected departmental spreadsheets.", pt_size=14.5, bold_color=COLOR_RED, space_after=8)
add_bullet_text(tf_p2, "Classroom & Lab Conflicts:", 
                "Classrooms and computing labs are allocated to simultaneous classes without room-type or capacity checks.", pt_size=14.5, bold_color=COLOR_RED, space_after=8)
add_bullet_text(tf_p2, "Student Cohort Clashes:", 
                "Students in the same semester face overlapping lectures or lab batches due to unsynchronized planning.", pt_size=14.5, bold_color=COLOR_RED, space_after=8)
add_bullet_text(tf_p2, "Contact Rule Violations:", 
                "Failure to enforce institutional contact rules: 2-credit labs (3 continuous slots), theory spreads, and lunch boundaries.", pt_size=14.5, bold_color=COLOR_RED, space_after=8)
add_bullet_text(tf_p2, "Schedule Drift & Lack of Audits:", 
                "Manual edits after approval cause unverified conflicts with zero change history or accountability.", pt_size=14.5, bold_color=COLOR_RED, space_after=8)

# Right Column: Engineered Solutions (Shortened by ~20%, 14.5 pt)
create_rect_panel(s2, Inches(6.833), Inches(1.55), Inches(5.7), Inches(5.35), 
                  "Engineered System Solutions", COLOR_PANEL_BG, COLOR_BORDER, COLOR_BLUE)
tb_s2 = s2.shapes.add_textbox(Inches(7.083), Inches(2.12), Inches(5.2), Inches(4.55))
tf_s2 = tb_s2.text_frame
tf_s2.word_wrap = True
tf_s2.margin_left = tf_s2.margin_top = tf_s2.margin_right = tf_s2.margin_bottom = 0

add_bullet_text(tf_s2, "Centralized Cross-Branch Core:", 
                "Single relational database manages 8+ departments, varied branch lengths (B.Tech, MCA, M.Tech), and fixed mappings.", pt_size=14.5, bold_color=COLOR_BLUE, space_after=8)
add_bullet_text(tf_s2, "Real-Time Conflict Detection:", 
                "Immediate UI feedback combined with authoritative backend validation stops clashes before saving.", pt_size=14.5, bold_color=COLOR_BLUE, space_after=8)
add_bullet_text(tf_s2, "Atomic Slot Reservation Locks:", 
                "Dedicated database reservation tables with composite unique keys physically prohibit double-bookings.", pt_size=14.5, bold_color=COLOR_BLUE, space_after=8)
add_bullet_text(tf_s2, "Automated Rule Enforcement:", 
                "Strict compliance with 12:30–14:00 lunch breaks, allowed 3-hour lab start slots (1, 2, 5, 6), and room capacities.", pt_size=14.5, bold_color=COLOR_BLUE, space_after=8)
add_bullet_text(tf_s2, "Formal Approval Lifecycle:", 
                "Multi-tier Draft -> Under Review -> Published state machine with full change logging in ScheduleChangeAudit.", pt_size=14.5, bold_color=COLOR_BLUE, space_after=8)

# ==============================================================================
# SLIDE 3: SYSTEM ARCHITECTURE
# ==============================================================================
s3 = prs.slides.add_slide(blank_layout)
add_minimal_header(s3, 3, "System Architecture & Request Lifecycle", 
                   "Full-stack decoupled architecture integrating Django 5, DRF, MySQL 8, Redis, and React 18")

# Left Column: Layered Architecture Details (14.5 pt text)
create_rect_panel(s3, Inches(0.8), Inches(1.55), Inches(5.7), Inches(5.35), 
                  "Full-Stack Architectural Layers", COLOR_PANEL_BG, COLOR_BORDER, COLOR_NAVY)
tb_l3 = s3.shapes.add_textbox(Inches(1.05), Inches(2.12), Inches(5.2), Inches(4.55))
tf_l3 = tb_l3.text_frame
tf_l3.word_wrap = True
tf_l3.margin_left = tf_l3.margin_top = tf_l3.margin_right = tf_l3.margin_bottom = 0

add_bullet_text(tf_l3, "1. Frontend (React 18 + TS + Vite):", 
                "Custom timetable grid, debounced placement pre-check, TanStack Query state, and native WebSockets.", pt_size=14.5, bold_color=COLOR_BLUE, space_after=10)
add_bullet_text(tf_l3, "2. API & Security Layer (Django 5 + DRF):", 
                "REST endpoints with JWT authentication, role-based access (Super Admin, Branch Coordinator), and branch scoping.", pt_size=14.5, bold_color=COLOR_BLUE, space_after=10)
add_bullet_text(tf_l3, "3. Business Logic & Validation Engine:", 
                "Decoupled services: TimetableValidator (11 hard rules), ReservationService (atomic locking), and PublicationService.", pt_size=14.5, bold_color=COLOR_BLUE, space_after=10)
add_bullet_text(tf_l3, "4. Database & Queue Layer (MySQL 8 + Redis):", 
                "MySQL 8 InnoDB with strict transactions and unique reservation constraints; Redis powering Channels and Celery.", pt_size=14.5, bold_color=COLOR_BLUE, space_after=10)

# Right Column: End-to-End Request Journey Flow
create_rect_panel(s3, Inches(6.833), Inches(1.55), Inches(5.7), Inches(5.35), 
                  "End-to-End Request Lifecycle", COLOR_PANEL_BG, COLOR_BORDER, COLOR_NAVY)

flow_nodes = [
    ("1. Coordinator Action", "User selects subject, room, and time slot on the grid.\nFrontend triggers debounced pre-validation.", Inches(2.15)),
    ("2. Authoritative Validation", "POST /api/timetable/validate\nBackend TimetableValidator evaluates all 11 constraint rules.", Inches(3.4)),
    ("3. Atomic Reservation Commit", "POST /api/timetable/meetings\nTimetableReservationService inserts meeting and locks DB rows.", Inches(4.65)),
    ("4. Real-Time Broadcast", "Django Channels broadcasts WebSocket update to all peers.\nTimetable revisions synchronized instantly across all clients.", Inches(5.9))
]

for title, desc, top_pos in flow_nodes:
    rect = s3.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(7.083), top_pos, Inches(5.2), Inches(0.98))
    rect.fill.solid()
    rect.fill.fore_color.rgb = COLOR_WHITE
    rect.line.color.rgb = COLOR_BORDER
    rect.line.width = Pt(1)

    tb = s3.shapes.add_textbox(Inches(7.2), top_pos + Inches(0.08), Inches(4.96), Inches(0.82))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p1 = tf.paragraphs[0]
    p1.text = title
    p1.font.name = FONT_FAMILY
    p1.font.size = Pt(14)
    p1.font.bold = True
    p1.font.color.rgb = COLOR_BLUE
    p1.space_after = Pt(2)
    p2 = tf.add_paragraph()
    p2.text = desc
    p2.font.name = FONT_FAMILY
    p2.font.size = Pt(12)
    p2.font.color.rgb = COLOR_TEXT_MAIN

# Flow Arrows
for arrow_top in [Inches(3.15), Inches(4.4), Inches(5.65)]:
    add_solid_arrow(s3, MSO_SHAPE.DOWN_ARROW, Inches(9.58), arrow_top, Inches(0.18), Inches(0.2), COLOR_BLUE)

# ==============================================================================
# SLIDE 4: DATABASE DESIGN & ER DIAGRAM
# ==============================================================================
s4 = prs.slides.add_slide(blank_layout)
add_minimal_header(s4, 4, "Database Design & Entity Relationship Architecture", 
                   "Relational schema engineered in MySQL 8.x InnoDB with atomic conflict-reservation tables")

# Left Section: 3 Rectangular Cards (Concise, Clean Padding)
# Card 1: Academic Hierarchy
create_rect_panel(s4, Inches(0.8), Inches(1.55), Inches(5.3), Inches(1.65), 
                  "1. Academic Hierarchy & Offerings", COLOR_PANEL_BG, COLOR_BORDER, COLOR_NAVY)
tb_e1 = s4.shapes.add_textbox(Inches(1.0), Inches(2.05), Inches(4.9), Inches(1.05))
tfe1 = tb_e1.text_frame
tfe1.word_wrap = True
tfe1.margin_left = tfe1.margin_top = tfe1.margin_right = tfe1.margin_bottom = 0
add_bullet_text(tfe1, "Department 1:N Branch:", "Branch defines degree (e.g. B.Tech) & max_semesters (8).", pt_size=13, space_after=3)
add_bullet_text(tfe1, "Cohort 1:N InstructionGroup:", "Instruction groups (e.g. 3A-L1) represent atomic student units.", pt_size=13, space_after=3)
add_bullet_text(tfe1, "TeachingAssignment:", "Pre-mapped binding: CourseOffering + Professor + InstructionGroup.", pt_size=13, space_after=3)

# Card 2: Facilities, Users & Availability
create_rect_panel(s4, Inches(0.8), Inches(3.35), Inches(5.3), Inches(1.65), 
                  "2. Facilities & Access Control", COLOR_PANEL_BG, COLOR_BORDER, COLOR_NAVY)
tb_e2 = s4.shapes.add_textbox(Inches(1.0), Inches(3.85), Inches(4.9), Inches(1.05))
tfe2 = tb_e2.text_frame
tfe2.word_wrap = True
tfe2.margin_left = tfe2.margin_top = tfe2.margin_right = tfe2.margin_bottom = 0
add_bullet_text(tfe2, "Campus 1:N Building 1:N Room:", "Room stores room_type (CLASSROOM, LABS) and capacity (60).", pt_size=13, space_after=3)
add_bullet_text(tfe2, "Role-Based Access Control:", "Roles: SUPER_ADMIN, BRANCH_COORDINATOR (branch-scoped), PROFESSOR.", pt_size=13, space_after=3)
add_bullet_text(tfe2, "Unavailability Calendars:", "ProfessorUnavailability and RoomUnavailability store slot blocks.", pt_size=13, space_after=3)

# Card 3: Core Reservation Tables
create_rect_panel(s4, Inches(0.8), Inches(5.15), Inches(5.3), Inches(1.75), 
                  "3. Core Conflict Reservation Tables", COLOR_PANEL_BG, COLOR_BORDER, COLOR_RED)
tb_e3 = s4.shapes.add_textbox(Inches(1.0), Inches(5.65), Inches(4.9), Inches(1.15))
tfe3 = tb_e3.text_frame
tfe3.word_wrap = True
tfe3.margin_left = tfe3.margin_top = tfe3.margin_right = tfe3.margin_bottom = 0
add_bullet_text(tfe3, "ProfessorSlotReservation:", "UNIQUE (schedule_version_id, professor_id, weekday, slot_no).", pt_size=13, bold_color=COLOR_RED, space_after=3)
add_bullet_text(tfe3, "RoomSlotReservation:", "UNIQUE (schedule_version_id, room_id, weekday, slot_no).", pt_size=13, bold_color=COLOR_RED, space_after=3)
add_bullet_text(tfe3, "GroupSlotReservation:", "UNIQUE (schedule_version_id, group_id, weekday, slot_no).", pt_size=13, bold_color=COLOR_RED, space_after=3)

# Right Section: CLEAN ACADEMIC ER DIAGRAM
create_rect_panel(s4, Inches(6.35), Inches(1.55), Inches(6.183), Inches(5.35), 
                  "Entity Relationship Diagram (MySQL 8 InnoDB)", COLOR_WHITE, COLOR_BORDER, COLOR_NAVY)

def draw_minimal_er_box(slide, left, top, width, height, title, attrs, border_color=COLOR_BORDER, title_color=COLOR_NAVY):
    rect = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    rect.fill.solid()
    rect.fill.fore_color.rgb = COLOR_PANEL_BG
    rect.line.color.rgb = border_color
    rect.line.width = Pt(1.2)

    tb = slide.shapes.add_textbox(left + Inches(0.08), top + Inches(0.06), width - Inches(0.16), height - Inches(0.12))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = FONT_FAMILY
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = title_color
    p.space_after = Pt(2)

    for attr in attrs:
        pa = tf.add_paragraph()
        pa.text = attr
        pa.font.name = FONT_CODE
        pa.font.size = Pt(10.5)
        pa.font.color.rgb = COLOR_TEXT_MAIN

# Column 1: Academic Domain (Left)
draw_minimal_er_box(s4, Inches(6.55), Inches(2.1), Inches(1.85), Inches(0.95), "Department", 
                    ["• code (PK)", "• name: varchar"])

draw_minimal_er_box(s4, Inches(6.55), Inches(3.45), Inches(1.85), Inches(1.1), "Branch", 
                    ["• id (PK)", "• dept_id (FK)", "• code, max_sems"])

draw_minimal_er_box(s4, Inches(6.55), Inches(4.9), Inches(1.85), Inches(1.25), "Cohort & Group", 
                    ["• Cohort (id, sem, sec)", "• InstructionGroup", "  (id, cohort_id, code)"])

# Column 2: Curriculum & Offerings (Middle)
draw_minimal_er_box(s4, Inches(8.55), Inches(2.1), Inches(1.85), Inches(0.95), "Course", 
                    ["• code (PK)", "• credit, course_type"])

draw_minimal_er_box(s4, Inches(8.55), Inches(3.45), Inches(1.85), Inches(1.1), "CurriculumItem", 
                    ["• id (PK)", "• branch_id (FK)", "• course_id (FK)"])

draw_minimal_er_box(s4, Inches(8.55), Inches(4.9), Inches(1.85), Inches(1.25), "TeachingAssignment", 
                    ["• id (PK)", "• offering_id (FK)", "• prof_id (FK)", "• group_id (FK)"])

# Column 3: Scheduled Meetings & Atomic Conflict Tables (Right)
draw_minimal_er_box(s4, Inches(10.55), Inches(2.1), Inches(1.8), Inches(1.1), "ScheduledMeeting", 
                    ["• id (PK), ver_id (FK)", "• assignment_id (FK)", "• room_id (FK), slot"])

draw_minimal_er_box(s4, Inches(10.55), Inches(3.55), Inches(1.8), Inches(0.9), "ProfReservation", 
                    ["• UNIQUE KEY:", " (ver, prof, day, slot)"], border_color=COLOR_RED, title_color=COLOR_RED)

draw_minimal_er_box(s4, Inches(10.55), Inches(4.65), Inches(1.8), Inches(0.9), "RoomReservation", 
                    ["• UNIQUE KEY:", " (ver, room, day, slot)"], border_color=COLOR_AMBER, title_color=COLOR_AMBER)

draw_minimal_er_box(s4, Inches(10.55), Inches(5.75), Inches(1.8), Inches(0.9), "GroupReservation", 
                    ["• UNIQUE KEY:", " (ver, grp, day, slot)"], border_color=COLOR_BLUE, title_color=COLOR_BLUE)

# Connectors
add_solid_arrow(s4, MSO_SHAPE.DOWN_ARROW, Inches(7.4), Inches(3.1), Inches(0.15), Inches(0.28), COLOR_BLUE)
add_solid_arrow(s4, MSO_SHAPE.DOWN_ARROW, Inches(7.4), Inches(4.58), Inches(0.15), Inches(0.28), COLOR_BLUE)

add_solid_arrow(s4, MSO_SHAPE.DOWN_ARROW, Inches(9.4), Inches(3.1), Inches(0.15), Inches(0.28), COLOR_BLUE)
add_solid_arrow(s4, MSO_SHAPE.DOWN_ARROW, Inches(9.4), Inches(4.58), Inches(0.15), Inches(0.28), COLOR_BLUE)

add_solid_arrow(s4, MSO_SHAPE.RIGHT_ARROW, Inches(8.42), Inches(5.4), Inches(0.11), Inches(0.15), COLOR_BLUE)
add_solid_arrow(s4, MSO_SHAPE.RIGHT_ARROW, Inches(10.42), Inches(3.8), Inches(0.11), Inches(0.15), COLOR_BLUE)

add_solid_arrow(s4, MSO_SHAPE.DOWN_ARROW, Inches(11.4), Inches(3.25), Inches(0.15), Inches(0.25), COLOR_RED)

# ER Bottom Note (Single Clean Line)
tb_ern = s4.shapes.add_textbox(Inches(6.55), Inches(6.55), Inches(5.8), Inches(0.25))
p_ern = tb_ern.text_frame.paragraphs[0]
p_ern.text = "Keys: (PK) Primary Key | (FK) Foreign Key | Composite UNIQUE KEY enforces atomic slot locks"
p_ern.font.size = Pt(9.5)
p_ern.font.color.rgb = COLOR_TEXT_MUTED

# ==============================================================================
# SLIDE 5: TIMETABLE MANAGEMENT - CREATION & TIMETABLE GRID
# ==============================================================================
s5 = prs.slides.add_slide(blank_layout)
add_minimal_header(s5, 5, "Timetable Management: Creation & Grid Representation", 
                   "Contact hours policy, administrative scoping, and the visual university timetable matrix")

# Left Section: 2 Simple Rectangular Cards (Concise, 13.5 pt)
create_rect_panel(s5, Inches(0.8), Inches(1.55), Inches(5.2), Inches(2.55), 
                  "Institutional Scheduling Rules", COLOR_PANEL_BG, COLOR_BORDER, COLOR_NAVY)
tb_r1 = s5.shapes.add_textbox(Inches(1.0), Inches(2.05), Inches(4.8), Inches(1.95))
tfr1 = tb_r1.text_frame
tfr1.word_wrap = True
tfr1.margin_left = tfr1.margin_top = tfr1.margin_right = tfr1.margin_bottom = 0
add_bullet_text(tfr1, "8-Slot Daily Matrix:", "4 morning slots (08:30–12:30) and 4 afternoon slots (14:00–18:00).", pt_size=13.5, space_after=4)
add_bullet_text(tfr1, "Mandatory Lunch Isolation:", "12:30–14:00 is absent from slot indexes; crossing is strictly blocked.", pt_size=13.5, space_after=4)
add_bullet_text(tfr1, "3-Credit Theory Pattern:", "Exactly 3 one-hour meetings weekly distributed on distinct weekdays.", pt_size=13.5, space_after=4)
add_bullet_text(tfr1, "2-Credit Laboratory Pattern:", "Exactly 2 meetings of 3 continuous slots (08:30–11:30 or 14:00–17:00).", pt_size=13.5, space_after=4)

create_rect_panel(s5, Inches(0.8), Inches(4.3), Inches(5.2), Inches(2.6), 
                  "Administrative Roles & Scoping", COLOR_PANEL_BG, COLOR_BORDER, COLOR_NAVY)
tb_r2 = s5.shapes.add_textbox(Inches(1.0), Inches(4.8), Inches(4.8), Inches(2.0))
tfr2 = tb_r2.text_frame
tfr2.word_wrap = True
tfr2.margin_left = tfr2.margin_top = tfr2.margin_right = tfr2.margin_bottom = 0
add_bullet_text(tfr2, "Branch-Scoped Coordinators:", "Coordinators edit only assigned branch cohorts; cross-branch access denied.", pt_size=13.5, space_after=4)
add_bullet_text(tfr2, "Super Admin Authority:", "University-wide overview across all 8+ departments with conflict inspection.", pt_size=13.5, space_after=4)
add_bullet_text(tfr2, "Fixed Professor Allocation:", "Professor is mapped to offering at curriculum setup; coordinator schedules room & slot.", pt_size=13.5, space_after=4)
add_bullet_text(tfr2, "Selective Bulk Clear:", "Atomic endpoint /api/timetable/clear removes cohort/branch meetings cleanly.", pt_size=13.5, space_after=4)

# Right Section: READABLE TIMETABLE GRID (Native Table, Fully In Bounds)
create_rect_panel(s5, Inches(6.25), Inches(1.55), Inches(6.283), Inches(5.35), 
                  "Frontend Timetable Grid (Sem 3 Sec A | Room 101)", COLOR_WHITE, COLOR_BORDER, COLOR_NAVY)

# Native Table (8 rows x 6 columns)
tbl_shape = s5.shapes.add_table(8, 6, Inches(6.45), Inches(2.1), Inches(5.883), Inches(4.65))
tbl = tbl_shape.table

tbl.columns[0].width = Inches(1.18)  # Time Slot
tbl.columns[1].width = Inches(0.94)  # Mon
tbl.columns[2].width = Inches(0.94)  # Tue
tbl.columns[3].width = Inches(0.94)  # Wed
tbl.columns[4].width = Inches(0.94)  # Thu
tbl.columns[5].width = Inches(0.94)  # Fri

grid_rows = [
    ("Time Slot", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"),
    ("Slot 1\n08:30–09:30", "CS301 (DBMS)\nDr. Sharma", "CS303 (OS)\nProf. Verma", "CS301 (DBMS)\nDr. Sharma", "[FREE]\nAvailable", "CS303 (OS)\nProf. Verma"),
    ("Slot 2\n09:30–10:30", "CS305 (CN)\nDr. Rao", "CS301 (DBMS)\nDr. Sharma", "CS305 (CN)\nDr. Rao", "CS305 (CN)\nDr. Rao", "[FREE]\nAvailable"),
    ("Slot 3\n10:30–11:30", "[FREE]\nAvailable", "[FREE]\nAvailable", "[FREE]\nAvailable", "[FREE]\nAvailable", "[FREE]\nAvailable"),
    ("Slot 4\n11:30–12:30", "[FREE]\nAvailable", "CS303 (OS)\nProf. Verma", "[FREE]\nAvailable", "[FREE]\nAvailable", "CS301 (DBMS)\nDr. Sharma"),
    ("12:30–14:00", "LUNCH BREAK", "LUNCH BREAK", "LUNCH BREAK", "LUNCH BREAK", "LUNCH BREAK"),
    ("Slots 5–7\n14:00–17:00", "CS302L Lab\nDr. Sharma (L1)", "[FREE]\nAvailable", "[FREE]\nAvailable", "CS302L Lab\nDr. Sharma (L1)", "[FREE]\nAvailable"),
    ("Slot 8\n17:00–18:00", "[FREE]\nAvailable", "[FREE]\nAvailable", "[FREE]\nAvailable", "[FREE]\nAvailable", "[FREE]\nAvailable")
]

for r_idx, row in enumerate(grid_rows):
    for c_idx, cell_value in enumerate(row):
        cell = tbl.cell(r_idx, c_idx)
        cell.text = cell_value
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        
        if r_idx == 0:
            cell.fill.solid()
            cell.fill.fore_color.rgb = COLOR_NAVY
            p.font.name = FONT_FAMILY
            p.font.size = Pt(11)
            p.font.bold = True
            p.font.color.rgb = COLOR_WHITE
        elif r_idx == 5:
            cell.fill.solid()
            cell.fill.fore_color.rgb = COLOR_TINT_AMBER
            p.font.name = FONT_FAMILY
            p.font.size = Pt(10)
            p.font.bold = True
            p.font.color.rgb = COLOR_AMBER
        elif c_idx == 0:
            cell.fill.solid()
            cell.fill.fore_color.rgb = COLOR_PANEL_BG
            p.font.name = FONT_FAMILY
            p.font.size = Pt(10)
            p.font.bold = True
            p.font.color.rgb = COLOR_NAVY
        elif "CS301" in cell_value or "CS303" in cell_value or "CS305" in cell_value:
            cell.fill.solid()
            cell.fill.fore_color.rgb = COLOR_TINT_BLUE
            p.font.name = FONT_FAMILY
            p.font.size = Pt(10)
            p.font.bold = True
            p.font.color.rgb = COLOR_BLUE
            if len(cell.text_frame.paragraphs) > 1:
                p2 = cell.text_frame.paragraphs[1]
                p2.font.name = FONT_FAMILY
                p2.font.size = Pt(9)
                p2.font.color.rgb = COLOR_TEXT_MAIN
        elif "CS302L" in cell_value:
            cell.fill.solid()
            cell.fill.fore_color.rgb = RGBColor(238, 242, 255)
            p.font.name = FONT_FAMILY
            p.font.size = Pt(10)
            p.font.bold = True
            p.font.color.rgb = RGBColor(67, 56, 202)
            if len(cell.text_frame.paragraphs) > 1:
                p2 = cell.text_frame.paragraphs[1]
                p2.font.name = FONT_FAMILY
                p2.font.size = Pt(9)
                p2.font.color.rgb = COLOR_TEXT_MAIN
        else:
            cell.fill.solid()
            cell.fill.fore_color.rgb = COLOR_TINT_GREEN
            p.font.name = FONT_FAMILY
            p.font.size = Pt(9.5)
            p.font.color.rgb = COLOR_GREEN

# ==============================================================================
# SLIDE 6: TIMETABLE GENERATION & SCHEDULING WORKFLOW (WITH LIVE UI SCREENSHOT)
# ==============================================================================
s6 = prs.slides.add_slide(blank_layout)
add_minimal_header(s6, 6, "Timetable Scheduling Workflow & Live Planner UI", 
                   "End-to-end operational pipeline and real-time placement validation in the application")

# Left Panel: 6-Step Scheduling Workflow + Separation of Concerns
create_rect_panel(s6, Inches(0.8), Inches(1.50), Inches(5.10), Inches(5.45), 
                  "Scheduling Workflow & Authority", COLOR_PANEL_BG, COLOR_BORDER, COLOR_NAVY)

tb_wf = s6.shapes.add_textbox(Inches(1.00), Inches(2.02), Inches(4.70), Inches(4.75))
tf_wf = tb_wf.text_frame
tf_wf.word_wrap = True
tf_wf.margin_left = tf_wf.margin_top = tf_wf.margin_right = tf_wf.margin_bottom = 0

add_bullet_text(tf_wf, "1. Offering Selection:", "Select Cohort & Subject Offering; fixed faculty mapping loads automatically.", pt_size=12.5, bold_color=COLOR_BLUE, space_after=6)
add_bullet_text(tf_wf, "2. Room & Slot Selection:", "Pick physical classroom/lab, weekday, start slot, and duration.", pt_size=12.5, bold_color=COLOR_BLUE, space_after=6)
add_bullet_text(tf_wf, "3. Real-Time Pre-Check:", "Frontend calls POST /api/timetable/validate for instant slot availability.", pt_size=12.5, bold_color=COLOR_BLUE, space_after=6)
add_bullet_text(tf_wf, "4. Backend Validation:", "TimetableValidator enforces all 11 hard institutional constraints.", pt_size=12.5, bold_color=COLOR_BLUE, space_after=6)
add_bullet_text(tf_wf, "5. Atomic Commit:", "ReservationService executes transaction.atomic() and locks DB rows.", pt_size=12.5, bold_color=COLOR_BLUE, space_after=6)
add_bullet_text(tf_wf, "6. Live Sync & Audit:", "Revision counter increments; WebSocket broadcasts update to peers.", pt_size=12.5, bold_color=COLOR_BLUE, space_after=8)
add_bullet_text(tf_wf, "Client vs. Server:", "UI offers immediate visual cues (Green/Red); Backend guarantees strict DB-level locking.", pt_size=12.5, bold_color=COLOR_NAVY, space_after=4)

# Right Panel: Live Timetable Planner Application Screenshot
create_rect_panel(s6, Inches(6.10), Inches(1.50), Inches(6.433), Inches(5.45), 
                  "Application UI: Timetable Planner & Slot Validation", COLOR_WHITE, COLOR_BORDER, COLOR_NAVY)

img_planner = r"C:\Users\Dell\.gemini\antigravity\brain\f929bef4-cf9b-486e-b752-eaf7cb31e871\.user_uploaded\media_1795628093780_c0729148.jpg"
# 1024 x 589 -> width=6.10", height=3.51"
s6.shapes.add_picture(img_planner, Inches(6.266), Inches(2.08), width=Inches(6.10), height=Inches(3.51))

# Thin crisp border around screenshot
img6_border = s6.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6.266), Inches(2.08), Inches(6.10), Inches(3.51))
img6_border.fill.background()
img6_border.line.color.rgb = COLOR_BORDER
img6_border.line.width = Pt(1)

# Technical Caption below Screenshot
tb_cap6 = s6.shapes.add_textbox(Inches(6.266), Inches(5.70), Inches(6.10), Inches(1.15))
tf_cap6 = tb_cap6.text_frame
tf_cap6.word_wrap = True
tf_cap6.margin_left = tf_cap6.margin_top = tf_cap6.margin_right = tf_cap6.margin_bottom = 0
add_bullet_text(tf_cap6, "Live Application Screenshot:", 
                "Placing CA104 – Data Structures Lab (2×3h, Room CS-LAB2) automatically highlights valid slots in green (Available: + Click to Place) and flags conflicts in red (Batch Busy, Lunch Break 12:30–14:00, Day Ended).", 
                pt_size=12, bold_color=COLOR_BLUE, space_after=2)

# ==============================================================================
# SLIDE 7: COLLISION DETECTION: CONCEPT AND TYPES (FIXED OVERFLOW & REFINED)
# ==============================================================================
s7 = prs.slides.add_slide(blank_layout)
add_minimal_header(s7, 7, "Collision Detection: Core Concept & Conflict Taxonomies", 
                   "Mathematical definitions and institutional taxonomy of timetable collisions")

# 3 Conflict Type Columns (Concise & Refined by ~20%)
types_data = [
    ("1. Faculty Collision (PROFESSOR_BUSY)", COLOR_RED, [
        ("Institutional Rule:", "A teacher cannot conduct two classes at the same time anywhere across the university."),
        ("Cross-Branch Scope:", "Applies institution-wide. If Dr. Sharma is booked in B.Tech, an MCA coordinator cannot book him."),
        ("Multi-Slot Blocking:", "For a 3-hour lab (Slots 1–3), the professor is completely blocked for all 3 slots across all departments.")
    ]),
    ("2. Classroom Collision (ROOM_BUSY)", COLOR_AMBER, [
        ("Physical Constraint:", "The same physical facility cannot host concurrent classes during overlapping periods."),
        ("Room Compatibility:", "Specialized courses require specific facilities (Computer Labs require COMPUTER_LAB; theory requires CLASSROOM)."),
        ("Capacity Protection:", "A cohort of 60 students cannot be scheduled into a room with capacity of 40 (CAPACITY_INSUFFICIENT).")
    ]),
    ("3. Student Collision (GROUP_BUSY)", COLOR_BLUE, [
        ("Student Attendance:", "Students in the same cohort (Sem 3 Sec A) cannot attend concurrent classes or conflicting lectures."),
        ("Lab Batch Granularity:", "Cohort is split into InstructionGroups (3A-L1, 3A-L2). Separate lab groups can occupy different labs simultaneously."),
        ("Overlapping Protection:", "Prevents scheduling elective courses or labs that overlap with mandatory cohort lectures.")
    ])
]

for idx, (title, color, bullets) in enumerate(types_data):
    create_rect_panel(s7, Inches(0.8 + idx * 3.98), Inches(1.55), Inches(3.77), Inches(3.1), 
                      title, COLOR_PANEL_BG, COLOR_BORDER, color)
    tb = s7.shapes.add_textbox(Inches(1.0 + idx * 3.98), Inches(2.05), Inches(3.37), Inches(2.5))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    for b_prefix, b_text in bullets:
        add_bullet_text(tf, b_prefix, b_text, pt_size=12, bold_color=color, space_after=5)

# Bottom Card: Exact-Time vs Overlapping Multi-Slot Conflicts (INCREASED HEIGHT, SHORTENED TEXT, PERFECT FIT)
create_rect_panel(s7, Inches(0.8), Inches(4.8), Inches(11.733), Inches(2.15), 
                  "Exact-Time vs. Overlapping Multi-Slot Conflicts", COLOR_PANEL_BG, COLOR_BORDER, COLOR_NAVY)

tb_comp = s7.shapes.add_textbox(Inches(1.05), Inches(5.3), Inches(11.233), Inches(1.55))
tfcomp = tb_comp.text_frame
tfcomp.word_wrap = True
tfcomp.margin_left = tfcomp.margin_top = tfcomp.margin_right = tfcomp.margin_bottom = 0

add_bullet_text(tfcomp, "Exact-Time Conflict:", 
                "Occurs when two 1-hour meetings attempt to occupy the exact same slot (e.g., Monday Slot 1, 08:30–09:30) for the same professor or room.", 
                pt_size=13, bold_color=COLOR_BLUE, space_after=3)
add_bullet_text(tfcomp, "Overlapping Multi-Slot Conflict:", 
                "Occurs when a multi-hour class (e.g. 3-hour Lab in Slots 1–3) overlaps with any class in that range (e.g. a lecture at Slot 2).", 
                pt_size=13, bold_color=COLOR_RED, space_after=3)
add_bullet_text(tfcomp, "Mathematical Overlap Condition:", 
                "Target Slots = [start_slot, start_slot + duration_slots - 1]. Two intervals overlap when: NOT (end_1 < start_2 OR start_1 > end_2). Every discrete slot generates an independent atomic reservation record.", 
                pt_size=13, bold_color=COLOR_BLUE, space_after=3)

# ==============================================================================
# SLIDE 8: REAL-TIME COLLISION DETECTION: IMPLEMENTATION & LOGIC
# ==============================================================================
s8 = prs.slides.add_slide(blank_layout)
add_minimal_header(s8, 8, "Real-Time Collision Detection: Implementation & Logic", 
                   "Authoritative validation pipeline and database-level reservation enforcement")

# Left Column: Part 1 - Slot & Interval Validation (Points 1, 2, 3, 4)
create_rect_panel(s8, Inches(0.8), Inches(1.55), Inches(5.7), Inches(5.35), 
                  "1. Slot & Interval Validation", COLOR_PANEL_BG, COLOR_BORDER, COLOR_NAVY)

tb_sq1 = s8.shapes.add_textbox(Inches(1.05), Inches(2.15), Inches(5.2), Inches(4.55))
tfsq1 = tb_sq1.text_frame
tfsq1.word_wrap = True
tfsq1.margin_left = tfsq1.margin_top = tfsq1.margin_right = tfsq1.margin_bottom = 0

add_bullet_text(tfsq1, "1. Target Slot Computation:", 
                "Identifies all occupied slots using start time and duration. Rejects invalid slot boundaries.", pt_size=14.5, bold_color=COLOR_BLUE, space_after=12)
add_bullet_text(tfsq1, "2. Lunch Break Protection:", 
                "Prevents classes from crossing the mandatory 12:30–14:00 lunch break.", pt_size=14.5, bold_color=COLOR_BLUE, space_after=12)
add_bullet_text(tfsq1, "3. Lab Start Restrictions:", 
                "Restricts 3-hour laboratory sessions to approved starting slots.", pt_size=14.5, bold_color=COLOR_BLUE, space_after=12)
add_bullet_text(tfsq1, "4. Multi-Entity Collision Checks:", 
                "Checks ProfessorSlotReservation, RoomSlotReservation, and GroupSlotReservation to identify conflicts.", pt_size=14.5, bold_color=COLOR_BLUE, space_after=12)

# Right Column: Part 2 - Facility Checks & Database Locking (Points 5, 6, 7)
create_rect_panel(s8, Inches(6.833), Inches(1.55), Inches(5.7), Inches(5.35), 
                  "2. Facility Checks & Database Locking", COLOR_PANEL_BG, COLOR_BORDER, COLOR_NAVY)

tb_sq2 = s8.shapes.add_textbox(Inches(7.083), Inches(2.15), Inches(5.2), Inches(4.55))
tfsq2 = tb_sq2.text_frame
tfsq2.word_wrap = True
tfsq2.margin_left = tfsq2.margin_top = tfsq2.margin_right = tfsq2.margin_bottom = 0

add_bullet_text(tfsq2, "5. Capacity & Room Compatibility:", 
                "Checks classroom capacity and ensures the room type matches the practical or theory class requirements.", pt_size=14.5, bold_color=COLOR_BLUE, space_after=18)
add_bullet_text(tfsq2, "6. Database Constraint Enforcement:", 
                "Composite UNIQUE constraints prevent duplicate reservations. Conflicts trigger transaction rollback and an appropriate error response.", pt_size=14.5, bold_color=COLOR_RED, space_after=18)
add_bullet_text(tfsq2, "7. Real-Time WebSocket Notification:", 
                "Notifies connected clients about timetable updates and the latest revision, if supported by the actual implementation.", pt_size=14.5, bold_color=COLOR_GREEN, space_after=18)

# ==============================================================================
# SLIDE 9: PRACTICAL SCENARIO & CONFLICT WALKTHROUGH
# ==============================================================================
s9 = prs.slides.add_slide(blank_layout)
add_minimal_header(s9, 9, "Collision Detection: Practical Scenarios & Walkthrough", 
                   "Demonstration of timetable conflict identification, rejection, and resolution")

w_grid = Inches(5.7)
h_grid = Inches(2.55)

# Top-Left: Initial State
create_rect_panel(s9, Inches(0.8), Inches(1.55), w_grid, h_grid, 
                  "1. Initial Timetable State (Existing Schedule)", COLOR_PANEL_BG, COLOR_BORDER, COLOR_NAVY)
tb_s1 = s9.shapes.add_textbox(Inches(1.05), Inches(2.05), Inches(5.2), Inches(1.95))
tfs1 = tb_s1.text_frame
tfs1.word_wrap = True
tfs1.margin_left = tfs1.margin_top = tfs1.margin_right = tfs1.margin_bottom = 0
add_bullet_text(tfs1, "Existing Class:", "CS301 (DBMS) with Dr. Sharma on Monday Slot 1 (08:30–09:30) in Room 101.", pt_size=13.5, space_after=4)
add_bullet_text(tfs1, "Database Reservations Locked:", "ProfessorSlotReservation: (ver=1, prof=Dr. Sharma, day=1, slot=1)\nRoomSlotReservation: (ver=1, room=Room 101, day=1, slot=1)", pt_size=13, space_after=4)

# Top-Right: Conflicting Attempt
create_rect_panel(s9, Inches(6.833), Inches(1.55), w_grid, h_grid, 
                  "2. Conflicting Scheduling Attempt", COLOR_TINT_RED, COLOR_RED, COLOR_RED)
tb_s2 = s9.shapes.add_textbox(Inches(7.083), Inches(2.05), Inches(5.2), Inches(1.95))
tfs2 = tb_s2.text_frame
tfs2.word_wrap = True
tfs2.margin_left = tfs2.margin_top = tfs2.margin_right = tfs2.margin_bottom = 0
add_bullet_text(tfs2, "Coordinator Action:", "Attempting to schedule CS302L (DBMS Lab, 3 slots) for Dr. Sharma on Monday Slot 1 in Lab 1.", pt_size=13.5, bold_color=COLOR_RED, space_after=4)
add_bullet_text(tfs2, "Conflict Identification:", "Target slots [1, 2, 3] overlap with Slot 1 where Dr. Sharma is already booked! Backend immediately detects collision.", pt_size=13.5, bold_color=COLOR_RED, space_after=4)

# Bottom-Left: Backend API Response
create_rect_panel(s9, Inches(0.8), Inches(4.35), w_grid, h_grid, 
                  "3. Backend Error Response (HTTP 409)", COLOR_CODE_BG, COLOR_NAVY, COLOR_WHITE)
tb_s3 = s9.shapes.add_textbox(Inches(1.0), Inches(4.85), Inches(5.3), Inches(1.95))
tfs3 = tb_s3.text_frame
tfs3.word_wrap = True
tfs3.margin_left = tfs3.margin_top = tfs3.margin_right = tfs3.margin_bottom = 0
p_s3 = tfs3.paragraphs[0]
p_s3.text = """HTTP/1.1 409 Conflict  (or allowed: false)
Content-Type: application/json

{
  "allowed": false,
  "conflicts": [
    {
      "type": "PROFESSOR_BUSY",
      "slot": 1,
      "message": "Professor Dr. Sharma is already scheduled at this slot."
    }
  ]
}"""
p_s3.font.name = FONT_CODE
p_s3.font.size = Pt(11)
p_s3.font.color.rgb = COLOR_CODE_TEXT

# Bottom-Right: Final Valid Resolution
create_rect_panel(s9, Inches(6.833), Inches(4.35), w_grid, h_grid, 
                  "4. Final Valid Timetable Resolution", COLOR_TINT_GREEN, COLOR_GREEN, COLOR_GREEN)
tb_s4 = s9.shapes.add_textbox(Inches(7.083), Inches(4.85), Inches(5.2), Inches(1.95))
tfs4 = tb_s4.text_frame
tfs4.word_wrap = True
tfs4.margin_left = tfs4.margin_top = tfs4.margin_right = tfs4.margin_bottom = 0
add_bullet_text(tfs4, "Rescheduling Action:", "Coordinator places DBMS Lab in Monday Afternoon: Slot 5 (14:00–17:00, Slots 5, 6, 7) in Lab 1.", pt_size=13.5, bold_color=COLOR_GREEN, space_after=4)
add_bullet_text(tfs4, "Authoritative Commit:", "Dr. Sharma, Lab 1, and student group 3A-L1 are all free. Backend writes meeting and inserts 3 reservation rows with HTTP 201 Created.", pt_size=13.5, bold_color=COLOR_GREEN, space_after=4)

# ==============================================================================
# SLIDE 10: TIMETABLE APPROVAL WORKFLOW (FIXED OVERFLOW & REFINED)
# ==============================================================================
s10 = prs.slides.add_slide(blank_layout)
add_minimal_header(s10, 10, "Timetable Approval Workflow & Version Lifecycle", 
                   "Structured state transitions, role permissions, pre-publication validation sweeps, and edit locks")

# 4 Horizontal Lifecycle Stage Blocks (Top Row - Concise, 13 pt text)
st_w = Inches(2.78)
st_gap = Inches(0.2)
states_data = [
    ("1. DRAFT STATUS", "Branch Coordinators create and edit meetings. Each modification increments the revision number.", COLOR_BLUE),
    ("2. UNDER_REVIEW", "Coordinator or Admin submits draft for review. Coordinators cannot edit after submission.", COLOR_AMBER),
    ("3. PRE-PUBLISH SWEEP", "Automated full_sweep_validation() checks all meetings. Publication requires 0 unresolved conflicts.", COLOR_NAVY),
    ("4. PUBLISHED", "Super Admin publishes timetable. Previous published version is archived and editing is locked.", COLOR_GREEN)
]

for idx, (st_t, st_d, st_col) in enumerate(states_data):
    c_x = Inches(0.8) + idx * (st_w + st_gap)
    rect = s10.shapes.add_shape(MSO_SHAPE.RECTANGLE, c_x, Inches(1.55), st_w, Inches(1.8))
    rect.fill.solid()
    rect.fill.fore_color.rgb = COLOR_PANEL_BG
    rect.line.color.rgb = COLOR_BORDER
    rect.line.width = Pt(1)

    tb = s10.shapes.add_textbox(c_x + Inches(0.15), Inches(1.7), st_w - Inches(0.3), Inches(1.5))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p1 = tf.paragraphs[0]
    p1.text = st_t
    p1.font.name = FONT_FAMILY
    p1.font.size = Pt(15)
    p1.font.bold = True
    p1.font.color.rgb = st_col
    p1.space_after = Pt(4)
    p2 = tf.add_paragraph()
    p2.text = st_d
    p2.font.name = FONT_FAMILY
    p2.font.size = Pt(12.5)
    p2.font.color.rgb = COLOR_TEXT_MAIN

# Connecting Arrows
for arr_x in [Inches(3.64), Inches(6.62), Inches(9.6)]:
    add_solid_arrow(s10, MSO_SHAPE.RIGHT_ARROW, arr_x, Inches(2.3), Inches(0.15), Inches(0.2), COLOR_BLUE)

# Bottom Left: Governance Policies & Immutability Rules (CONCISE VERSION REQUESTED BY USER)
create_rect_panel(s10, Inches(0.8), Inches(3.6), Inches(5.7), Inches(3.35), 
                  "Governance Policies & Immutability Rules", COLOR_PANEL_BG, COLOR_BORDER, COLOR_NAVY)
tb_gov = s10.shapes.add_textbox(Inches(1.05), Inches(4.1), Inches(5.2), Inches(2.75))
tfg = tb_gov.text_frame
tfg.word_wrap = True
tfg.margin_left = tfg.margin_top = tfg.margin_right = tfg.margin_bottom = 0

add_bullet_text(tfg, "Role-Based State Permissions:", 
                "Branch Coordinators create drafts and submit them for review. Only Super Admins can publish, unpublish, or return schedules to draft.", pt_size=13.5, space_after=6)
add_bullet_text(tfg, "Immutability & Edit Locking:", 
                "Published schedules are read-only. Modifications are rejected with VERSION_LOCKED.", pt_size=13.5, space_after=6)
add_bullet_text(tfg, "Rejection & Reapproval:", 
                "Admins can return schedules to DRAFT with a recorded rejection reason for coordinator revision.", pt_size=13.5, space_after=6)
add_bullet_text(tfg, "Emergency Rollback:", 
                "Super Admins can unpublish a schedule and return it to DRAFT when emergency rescheduling is required.", pt_size=13.5, space_after=6)

# Bottom Right: Lifecycle Service Endpoints (CONCISE & PROPERLY FORMATTED)
create_rect_panel(s10, Inches(6.833), Inches(3.6), Inches(5.7), Inches(3.35), 
                  "Lifecycle Service Endpoints", COLOR_CODE_BG, COLOR_NAVY, COLOR_WHITE)
tb_api = s10.shapes.add_textbox(Inches(7.05), Inches(4.1), Inches(5.3), Inches(2.75))
tfap = tb_api.text_frame
tfap.word_wrap = True
tfap.margin_left = tfap.margin_top = tfap.margin_right = tfap.margin_bottom = 0
ap = tfap.paragraphs[0]
ap.text = """# TimetablePublicationService Endpoints:
• POST /api/timetable/versions/{id}/submit-review
  -> Moves DRAFT to UNDER_REVIEW and locks coordinator editing.

• POST /api/timetable/versions/{id}/send-back
  -> Returns a rejected version to DRAFT with a reason.

• GET  /api/timetable/versions/{id}/validate-sweep
  -> Checks all meetings; publication is blocked if conflicts exist.

• POST /api/timetable/versions/{id}/publish
  -> Publishes a conflict-free version and archives prior versions.

• POST /api/timetable/versions/{id}/unpublish
  -> Returns a published version to DRAFT for emergency changes."""
ap.font.name = FONT_CODE
ap.font.size = Pt(10.5)
ap.font.color.rgb = COLOR_CODE_TEXT

# ==============================================================================
# SLIDE 11: APPLICATION UI SHOWCASE & AUTOMATED TEST SUITE
# ==============================================================================
s11 = prs.slides.add_slide(blank_layout)
add_minimal_header(s11, 11, "Application UI Showcase & Automated Test Suite", 
                   "Live portal screenshots and empirical test suite verification across core constraints")

# Top-Left Panel: Admin Dashboard Screenshot
create_rect_panel(s11, Inches(0.8), Inches(1.50), Inches(5.72), Inches(3.32), 
                  "1. Super Admin Dashboard & Operations Portal", COLOR_WHITE, COLOR_BORDER, COLOR_NAVY)

img_admin = r"C:\Users\Dell\.gemini\antigravity\brain\f929bef4-cf9b-486e-b752-eaf7cb31e871\.user_uploaded\media_1795627996539_96be543a.png"
# 1024 x 480 -> width=5.32", height=2.49"
s11.shapes.add_picture(img_admin, Inches(1.00), Inches(1.98), width=Inches(5.32), height=Inches(2.49))
img1_border = s11.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.00), Inches(1.98), Inches(5.32), Inches(2.49))
img1_border.fill.background()
img1_border.line.color.rgb = COLOR_BORDER
img1_border.line.width = Pt(1)

tb_cap1 = s11.shapes.add_textbox(Inches(1.00), Inches(4.50), Inches(5.32), Inches(0.28))
p_cap1 = tb_cap1.text_frame.paragraphs[0]
p_cap1.text = "Central portal: 12 depts/branches, 30 rooms, 297 courses, and audit logs."
p_cap1.font.name = FONT_FAMILY
p_cap1.font.size = Pt(10.5)
p_cap1.font.color.rgb = COLOR_TEXT_MUTED

# Top-Right Panel: Course Catalog & Weekly Patterns Screenshot
create_rect_panel(s11, Inches(6.813), Inches(1.50), Inches(5.72), Inches(3.32), 
                  "2. Course Catalog & Schedule Patterns", COLOR_WHITE, COLOR_BORDER, COLOR_NAVY)

img_catalog = r"C:\Users\Dell\.gemini\antigravity\brain\f929bef4-cf9b-486e-b752-eaf7cb31e871\.user_uploaded\media_1795628157977_b03b889d.jpg"
# 1024 x 547 -> height=2.49", width=4.66"
s11.shapes.add_picture(img_catalog, Inches(7.343), Inches(1.98), width=Inches(4.66), height=Inches(2.49))
img3_border = s11.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(7.343), Inches(1.98), Inches(4.66), Inches(2.49))
img3_border.fill.background()
img3_border.line.color.rgb = COLOR_BORDER
img3_border.line.width = Pt(1)

tb_cap3 = s11.shapes.add_textbox(Inches(7.013), Inches(4.50), Inches(5.32), Inches(0.28))
p_cap3 = tb_cap3.text_frame.paragraphs[0]
p_cap3.text = "Enforces credit delivery patterns (3×1h, 1×3h) and fixed faculty mappings."
p_cap3.font.name = FONT_FAMILY
p_cap3.font.size = Pt(10.5)
p_cap3.font.color.rgb = COLOR_TEXT_MUTED

# Bottom Panel: Empirical Automated Test Suite Results (2 Sub-columns)
create_rect_panel(s11, Inches(0.8), Inches(4.95), Inches(11.733), Inches(2.02), 
                  "Empirical Automated Test Suite Results (All 7 Core Cases PASSED)", COLOR_PANEL_BG, COLOR_BORDER, COLOR_GREEN)

tb_tc_l = s11.shapes.add_textbox(Inches(1.02), Inches(5.42), Inches(5.55), Inches(1.45))
tftc_l = tb_tc_l.text_frame
tftc_l.word_wrap = True
tftc_l.margin_left = tftc_l.margin_top = tftc_l.margin_right = tftc_l.margin_bottom = 0

add_bullet_text(tftc_l, "Test 1 (Free Slot):", "POST /validate returns 200 OK, allowed: true. [PASSED]", pt_size=11.5, bold_color=COLOR_GREEN, space_after=3)
add_bullet_text(tftc_l, "Test 2 (Faculty Clash):", "Occupied professor returns PROFESSOR_BUSY. [PASSED]", pt_size=11.5, bold_color=COLOR_GREEN, space_after=3)
add_bullet_text(tftc_l, "Test 3 (Lunch Block):", "Crossing slots 4–5 returns LUNCH_CROSSING. [PASSED]", pt_size=11.5, bold_color=COLOR_GREEN, space_after=3)
add_bullet_text(tftc_l, "Test 4 (Atomic Save):", "Writes rows across all 3 reservation tables. [PASSED]", pt_size=11.5, bold_color=COLOR_GREEN, space_after=3)

tb_tc_r = s11.shapes.add_textbox(Inches(6.80), Inches(5.42), Inches(5.55), Inches(1.45))
tftc_r = tb_tc_r.text_frame
tftc_r.word_wrap = True
tftc_r.margin_left = tftc_r.margin_top = tftc_r.margin_right = tftc_r.margin_bottom = 0

add_bullet_text(tftc_r, "Test 5 (Concurrency):", "Simultaneous booking raises HTTP 409 Conflict. [PASSED]", pt_size=11.5, bold_color=COLOR_GREEN, space_after=3)
add_bullet_text(tftc_r, "Test 6 (Publish Sweep):", "Clash blocks publish (HTTP 422); clean passes. [PASSED]", pt_size=11.5, bold_color=COLOR_GREEN, space_after=3)
add_bullet_text(tftc_r, "Test 7 (Rejection Flow):", "send_back_to_draft() logs reason & reverts status. [PASSED]", pt_size=11.5, bold_color=COLOR_GREEN, space_after=3)

# ==============================================================================
# SLIDE 12: CONCLUSION AND FUTURE SCOPE
# ==============================================================================
s12 = prs.slides.add_slide(blank_layout)
add_minimal_header(s12, 12, "Conclusion & Realistic Future Enhancements", 
                   "Project summary, key contributions, and future architectural roadmap")

# Left Column: Summary of Accomplishments (Concise, 14.5 pt)
create_rect_panel(s12, Inches(0.8), Inches(1.55), Inches(5.7), Inches(4.35), 
                  "Summary of Accomplishments", COLOR_PANEL_BG, COLOR_BORDER, COLOR_NAVY)
tb_sm = s12.shapes.add_textbox(Inches(1.05), Inches(2.12), Inches(5.2), Inches(3.6))
tfsm = tb_sm.text_frame
tfsm.word_wrap = True
tfsm.margin_left = tfsm.margin_top = tfsm.margin_right = tfsm.margin_bottom = 0

add_bullet_text(tfsm, "Guaranteed Conflict Elimination:", 
                "Eliminated timetable clashes through database-enforced atomic reservations across professors, rooms, and cohorts.", pt_size=14.5, space_after=8)
add_bullet_text(tfsm, "Institutional Policy Compliance:", 
                "Strictly enforced 12:30–14:00 lunch break isolation, 3-hour lab continuity, capacity constraints, and contact hours.", pt_size=14.5, space_after=8)
add_bullet_text(tfsm, "Robust Approval & Governance:", 
                "Engineered formal Draft -> Review -> Publish lifecycle with automated full-sweep validation and full audit logging.", pt_size=14.5, space_after=8)
add_bullet_text(tfsm, "Real-Time Collaborative UX:", 
                "Delivered responsive React frontend with WebSocket revision synchronization and immediate drag-and-drop conflict feedback.", pt_size=14.5, space_after=8)

# Right Column: Realistic Future Enhancements (Concise, 14.5 pt)
create_rect_panel(s12, Inches(6.833), Inches(1.55), Inches(5.7), Inches(4.35), 
                  "Realistic Future Enhancements", COLOR_PANEL_BG, COLOR_BORDER, COLOR_BLUE)
tb_ft = s12.shapes.add_textbox(Inches(7.083), Inches(2.12), Inches(5.2), Inches(3.6))
tfft = tb_ft.text_frame
tfft.word_wrap = True
tfft.margin_left = tfft.margin_top = tfft.margin_right = tfft.margin_bottom = 0

add_bullet_text(tfft, "Dynamic Substitution Engine:", 
                "Automated real-time substitute faculty recommendation when an assigned professor files approved medical/personal leave.", pt_size=14.5, space_after=8)
add_bullet_text(tfft, "Student Elective Clashing Matrix:", 
                "Integration of student elective choice distributions to automatically prevent cross-elective clashing for enrolled students.", pt_size=14.5, space_after=8)
add_bullet_text(tfft, "Mobile Progressive Web App (PWA):", 
                "Role-specific responsive mobile views for faculty and students with real-time class schedule change push notifications.", pt_size=14.5, space_after=8)
add_bullet_text(tfft, "Room Utilization Analytics:", 
                "Institutional heatmaps evaluating weekly room occupancy rates and energy-efficient classroom consolidation.", pt_size=14.5, space_after=8)

# Bottom Thank You & Q&A Box
ty_rect = s12.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(6.1), Inches(11.733), Inches(0.8))
ty_rect.fill.solid()
ty_rect.fill.fore_color.rgb = COLOR_NAVY
ty_rect.line.color.rgb = COLOR_NAVY
ty_tf = ty_rect.text_frame
ty_tf.vertical_anchor = MSO_ANCHOR.MIDDLE
ty_p = ty_tf.paragraphs[0]
ty_p.text = "THANK YOU  |  QUESTIONS & DISCUSSION INVITED"
ty_p.font.name = FONT_FAMILY
ty_p.font.size = Pt(17)
ty_p.font.bold = True
ty_p.font.color.rgb = COLOR_WHITE
ty_p.alignment = PP_ALIGN.CENTER

# Save presentation
saved_files = []
for candidate in ["smart_timetable_presentation.pptx", "smart_timetable_presentation_final.pptx"]:
    try:
        prs.save(candidate)
        saved_files.append(candidate)
    except PermissionError:
        print(f"Note: {candidate} is currently open/locked in PowerPoint.")

if not saved_files:
    fallback = "smart_timetable_presentation_restored.pptx"
    prs.save(fallback)
    saved_files.append(fallback)

print("Saved presentation to:", ", ".join(saved_files))
