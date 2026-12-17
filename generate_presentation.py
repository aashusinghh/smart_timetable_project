import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor

# ==========================================
# COLOR PALETTE DEFINITIONS (16:9 Widescreen)
# ==========================================
NAVY_DEEP    = RGBColor(11, 23, 44)      # #0B172C - Title & Header backgrounds
NAVY_CARD    = RGBColor(22, 38, 70)      # #162646 - Deep card backgrounds
NAVY_HEADER  = RGBColor(15, 30, 58)      # #0F1E3A
BLUE_ACCENT  = RGBColor(37, 99, 235)     # #2563EB - Primary Brand Blue
CYAN_ACCENT  = RGBColor(14, 165, 233)    # #0EA5E9 - Bright Cyan Accent
BG_LIGHT     = RGBColor(248, 250, 252)   # #F8FAFC - Off-white canvas
WHITE        = RGBColor(255, 255, 255)   # #FFFFFF
TEXT_DARK    = RGBColor(15, 23, 42)      # #0F172A - Body text
TEXT_MUTED   = RGBColor(100, 116, 139)   # #64748B - Secondary text
BORDER_COLOR = RGBColor(226, 232, 240)   # #E2E8F0 - Divider borders
RED_ACCENT   = RGBColor(225, 29, 72)     # #E11D48 - Error / Collision
GREEN_ACCENT = RGBColor(16, 185, 129)    # #10B981 - Success / Allowed
AMBER_ACCENT = RGBColor(217, 119, 6)     # #D97706 - Warning / Under Review
CODE_BG      = RGBColor(15, 23, 42)      # #0F172A - Code editor background
CODE_TEXT    = RGBColor(226, 232, 240)   # #E2E8F0 - Monospace text

SLIDE_WIDTH  = Inches(13.333)
SLIDE_HEIGHT = Inches(7.5)

prs = Presentation()
prs.slide_width = SLIDE_WIDTH
prs.slide_height = SLIDE_HEIGHT
blank_layout = prs.slide_layouts[6]

# ==========================================
# HELPER FUNCTIONS
# ==========================================
def add_header(slide, slide_num, category, title, subtitle):
    """Adds a standard top banner and header to standard slides."""
    # Top banner bar
    banner = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), SLIDE_WIDTH, Inches(1.15))
    banner.fill.solid()
    banner.fill.fore_color.rgb = NAVY_DEEP
    banner.line.color.rgb = NAVY_DEEP

    # Accent stripe
    stripe = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(1.15), SLIDE_WIDTH, Inches(0.06))
    stripe.fill.solid()
    stripe.fill.fore_color.rgb = CYAN_ACCENT
    stripe.line.color.rgb = CYAN_ACCENT

    # Text frame in header
    txBox = slide.shapes.add_textbox(Inches(0.8), Inches(0.12), Inches(10.5), Inches(0.95))
    tf = txBox.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

    p_cat = tf.paragraphs[0]
    p_cat.text = category.upper()
    p_cat.font.size = Pt(10)
    p_cat.font.bold = True
    p_cat.font.color.rgb = CYAN_ACCENT
    p_cat.font.name = 'Calibri'

    p_title = tf.add_paragraph()
    p_title.text = title
    p_title.font.size = Pt(20)
    p_title.font.bold = True
    p_title.font.color.rgb = WHITE
    p_title.font.name = 'Calibri'

    p_sub = tf.add_paragraph()
    p_sub.text = subtitle
    p_sub.font.size = Pt(11)
    p_sub.font.color.rgb = RGBColor(203, 213, 225)
    p_sub.font.name = 'Calibri'

    # Slide number badge on right
    num_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(11.8), Inches(0.35), Inches(0.85), Inches(0.45))
    num_box.fill.solid()
    num_box.fill.fore_color.rgb = NAVY_CARD
    num_box.line.color.rgb = CYAN_ACCENT
    num_box.line.width = Pt(1)
    ntf = num_box.text_frame
    np = ntf.paragraphs[0]
    np.text = f"{slide_num:02d} / 12"
    np.font.size = Pt(11)
    np.font.bold = True
    np.font.color.rgb = WHITE
    np.alignment = PP_ALIGN.CENTER

    # Footer
    add_footer(slide)

def add_footer(slide):
    """Standard presentation footer."""
    ft_box = slide.shapes.add_textbox(Inches(0.8), Inches(7.15), Inches(11.733), Inches(0.3))
    ft = ft_box.text_frame
    ft.margin_left = ft.margin_top = ft.margin_right = ft.margin_bottom = 0
    p = ft.paragraphs[0]
    p.text = "Smart Timetable Management System | Academic Project Presentation | Final Year B.Tech / University Examination"
    p.font.size = Pt(9.5)
    p.font.color.rgb = TEXT_MUTED
    p.font.name = 'Calibri'

def create_card(slide, left, top, width, height, title=None, fill_color=WHITE, border_color=BORDER_COLOR, title_color=NAVY_DEEP):
    """Creates a rounded container card for grouping concepts."""
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    card.fill.solid()
    card.fill.fore_color.rgb = fill_color
    card.line.color.rgb = border_color
    card.line.width = Pt(1.2)

    if title:
        header_box = slide.shapes.add_textbox(left + Inches(0.2), top + Inches(0.15), width - Inches(0.4), Inches(0.4))
        htf = header_box.text_frame
        htf.margin_left = htf.margin_top = htf.margin_right = htf.margin_bottom = 0
        hp = htf.paragraphs[0]
        hp.text = title
        hp.font.size = Pt(13)
        hp.font.bold = True
        hp.font.color.rgb = title_color
        hp.font.name = 'Calibri'
    return card

def add_bullet_point(tf, bold_prefix, text, pt_size=11, text_color=TEXT_DARK, bold_color=BLUE_ACCENT, space_after=6):
    p = tf.add_paragraph()
    p.font.size = Pt(pt_size)
    p.font.name = 'Calibri'
    p.space_after = Pt(space_after)

    run_b = p.add_run()
    run_b.text = bold_prefix + " "
    run_b.font.bold = True
    run_b.font.color.rgb = bold_color

    run_t = p.add_run()
    run_t.text = text
    run_t.font.bold = False
    run_t.font.color.rgb = text_color

def set_shape_bg(slide, color=BG_LIGHT):
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), SLIDE_WIDTH, SLIDE_HEIGHT)
    bg.fill.solid()
    bg.fill.fore_color.rgb = color
    bg.line.color.rgb = color
    return bg

print("Helper functions initialized.")

# ==============================================================================
# SLIDE 1: PROJECT TITLE SLIDE
# ==============================================================================
s1 = prs.slides.add_slide(blank_layout)
set_shape_bg(s1, NAVY_DEEP)

# Geometric Decorative Accents
acc1 = s1.shapes.add_shape(MSO_SHAPE.RIGHT_TRIANGLE, Inches(9.5), Inches(0), Inches(3.833), Inches(7.5))
acc1.fill.solid()
acc1.fill.fore_color.rgb = NAVY_CARD
acc1.line.color.rgb = NAVY_CARD
acc1.rotation = 180

acc2 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.3), Inches(1.8), Inches(0.08))
acc2.fill.solid()
acc2.fill.fore_color.rgb = CYAN_ACCENT
acc2.line.color.rgb = CYAN_ACCENT

# Title & Subtitle
tb = s1.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(9.5), Inches(3.2))
tf = tb.text_frame
tf.word_wrap = True

p_badge = tf.paragraphs[0]
p_badge.text = "FINAL YEAR MAJOR PROJECT PRESENTATION | B.TECH CSE"
p_badge.font.size = Pt(12)
p_badge.font.bold = True
p_badge.font.color.rgb = CYAN_ACCENT

p_title = tf.add_paragraph()
p_title.text = "Smart Timetable Management System"
p_title.font.size = Pt(38)
p_title.font.bold = True
p_title.font.color.rgb = WHITE
p_title.space_before = Pt(8)
p_title.space_after = Pt(8)

p_sub = tf.add_paragraph()
p_sub.text = "An Enterprise-Grade, Multi-Department Timetable Scheduling Platform with Real-Time Collision Detection, Database-Enforced Atomic Slot Reservations, and Multi-Tier Review Workflow"
p_sub.font.size = Pt(14)
p_sub.font.color.rgb = RGBColor(203, 213, 225)

# 3 Feature Pills
pills_data = [
    ("Core Focus 1", "Conflict-Free Timetable Management", BLUE_ACCENT),
    ("Core Focus 2", "Real-Time Collision Detection (HTTP 409)", RED_ACCENT),
    ("Core Focus 3", "Atomic Verification & Approval Workflow", GREEN_ACCENT)
]
for i, (tag, desc, col) in enumerate(pills_data):
    pill = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8 + i * 3.8), Inches(4.5), Inches(3.6), Inches(1.05))
    pill.fill.solid()
    pill.fill.fore_color.rgb = NAVY_CARD
    pill.line.color.rgb = col
    pill.line.width = Pt(1.5)
    ptf = pill.text_frame
    ptf.margin_top = Inches(0.12)
    ptf.margin_left = Inches(0.2)
    pp1 = ptf.paragraphs[0]
    pp1.text = tag.upper()
    pp1.font.size = Pt(10)
    pp1.font.bold = True
    pp1.font.color.rgb = col
    pp2 = ptf.add_paragraph()
    pp2.text = desc
    pp2.font.size = Pt(11)
    pp2.font.color.rgb = WHITE
    pp2.font.bold = True

# Metadata Bar (Bottom)
meta_card = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(6.0), Inches(11.733), Inches(0.85))
meta_card.fill.solid()
meta_card.fill.fore_color.rgb = RGBColor(15, 30, 58)
meta_card.line.color.rgb = RGBColor(30, 58, 102)
mtf = meta_card.text_frame
mtf.margin_top = Inches(0.12)
mtf.margin_left = Inches(0.3)
mp = mtf.paragraphs[0]
mp.text = "Technologies: Python 3.12 | Django 5.x REST Framework | MySQL 8.x InnoDB | Redis & Channels WebSockets | React 18 & TypeScript"
mp.font.size = Pt(10.5)
mp.font.color.rgb = RGBColor(148, 163, 184)
mp2 = mtf.add_paragraph()
mp2.text = "Presented to: Department Project Evaluation Committee & External Academic Examiner"
mp2.font.size = Pt(10.5)
mp2.font.bold = True
mp2.font.color.rgb = WHITE

print("Slide 1 generated.")

# ==============================================================================
# SLIDE 2: PROBLEM STATEMENT & PROJECT OBJECTIVES
# ==============================================================================
s2 = prs.slides.add_slide(blank_layout)
set_shape_bg(s2)
add_header(s2, 2, "Academic Motivation", "Problem Statement & Project Objectives", 
           "Transforming manual, error-prone university scheduling into an authoritative, conflict-free digital architecture")

# Left Column: Problems in Manual Timetable Scheduling (Red Card)
c_left = create_card(s2, Inches(0.8), Inches(1.4), Inches(5.6), Inches(5.5), 
                     "Challenges of Manual Timetable Scheduling", WHITE, RGBColor(254, 205, 211), RED_ACCENT)
tb_l = s2.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.2), Inches(4.7))
tf_l = tb_l.text_frame
tf_l.word_wrap = True

add_bullet_point(tf_l, "Faculty Double-Booking:", 
                 "Teachers assigned across multiple branches or departments are frequently double-booked during identical time slots due to isolated department spreadsheets.", pt_size=10.5, bold_color=RED_ACCENT)
add_bullet_point(tf_l, "Classroom & Lab Conflicts:", 
                 "Physical rooms and high-demand specialized computing/hardware labs are mistakenly allocated to concurrent classes without capacity or type validation.", pt_size=10.5, bold_color=RED_ACCENT)
add_bullet_point(tf_l, "Student Cohort Clashes:", 
                 "Students in same semester/section face simultaneous lectures or overlapping lab batches due to lack of synchronized cohort scheduling.", pt_size=10.5, bold_color=RED_ACCENT)
add_bullet_point(tf_l, "Complex Delivery Violations:", 
                 "Failure to enforce institutional contact rules: 2-credit labs requiring 3 continuous slots, 3/4-credit theory distributions, and lunch break boundaries.", pt_size=10.5, bold_color=RED_ACCENT)
add_bullet_point(tf_l, "Fragile Approval & Drift:", 
                 "Manual updates after approvals lead to schedule drift, silent conflicts, and lack of historical change auditing.", pt_size=10.5, bold_color=RED_ACCENT)

# Right Column: Engineered Solutions in our System (Blue/Green Card)
c_right = create_card(s2, Inches(6.9), Inches(1.4), Inches(5.6), Inches(5.5), 
                      "Engineered System Solutions & Objectives", WHITE, RGBColor(191, 219, 254), BLUE_ACCENT)
tb_r = s2.shapes.add_textbox(Inches(7.1), Inches(2.0), Inches(5.2), Inches(4.7))
tf_r = tb_r.text_frame
tf_r.word_wrap = True

add_bullet_point(tf_r, "Centralized Cross-Branch Data:", 
                 "Single relational database manages 8+ departments, branches, degree lengths (B.Tech, MCA, M.Tech), fixed faculty assignments, and rooms.", pt_size=10.5, bold_color=BLUE_ACCENT)
add_bullet_point(tf_r, "Real-Time Conflict Detection:", 
                 "Client-side debounced pre-validation coupled with authoritative backend validation prevents any double-booking before saving.", pt_size=10.5, bold_color=BLUE_ACCENT)
add_bullet_point(tf_r, "Database-Level Reservation Locks:", 
                 "Dedicated slot-reservation tables with composite unique keys physically prohibit race conditions and concurrent double-bookings at DB level.", pt_size=10.5, bold_color=BLUE_ACCENT)
add_bullet_point(tf_r, "Automated Institutional Constraints:", 
                 "Strict enforcement of mandatory 12:30–14:00 lunch break, 3-hour lab start slot restrictions, room capacity limits, and weekly meeting quotas.", pt_size=10.5, bold_color=BLUE_ACCENT)
add_bullet_point(tf_r, "Formal Lifecycle & Audit Trail:", 
                 "Multi-tier Draft -> Under Review -> Published approval state machine with comprehensive ScheduleChangeAudit logging for full accountability.", pt_size=10.5, bold_color=BLUE_ACCENT)

print("Slide 2 generated.")

# ==============================================================================
# SLIDE 3: SYSTEM ARCHITECTURE
# ==============================================================================
s3 = prs.slides.add_slide(blank_layout)
set_shape_bg(s3)
add_header(s3, 3, "Technical Infrastructure", "System Architecture & Request Lifecycle", 
           "Full-stack decoupled architecture integrating Django 5, DRF, MySQL 8, Redis, Channels, and React 18")

# 4 Layer Cards: Horizontal Flow Architecture
layers = [
    ("1. Frontend Client Layer", "React 18 + TypeScript + Vite", [
        ("UI Components:", "Custom Timetable Planner Grid, Drag-and-Drop / Slot Selector, Sidebar Offerings"),
        ("State & Cache:", "TanStack Query v5 with optimistic queries, debounced validation triggers"),
        ("Styling & Icons:", "Tailwind CSS responsive design with dark mode, Lucide React icons"),
        ("WebSocket Client:", "Native WebSocket client connecting to /ws/timetable/{version_id}/")
    ], Inches(0.8), Inches(1.4), Inches(2.75)),

    ("2. Gateway & API Layer", "ASGI Daphne + Django 5 + DRF", [
        ("REST Endpoints:", "JWT-authenticated API views for validation, meetings, audits, and versions"),
        ("RBAC Security:", "Super Admin, Branch Coordinator, Professor role permissions & branch scoping"),
        ("WebSocket Routing:", "Django Channels consumers handling real-time revision sync & conflict broadcast"),
        ("API Contracts:", "drf-spectacular OpenAPI 3 schemas for strictly-typed serialization")
    ], Inches(3.75), Inches(1.4), Inches(2.75)),

    ("3. Business Logic Services", "Core Scheduling Engine", [
        ("TimetableValidator:", "Authoritative 11-rule engine evaluating conflicts, room types, capacities, lunch breaks"),
        ("ReservationService:", "Transactional unit executing atomic 10-step save and slot reservation locking"),
        ("PublicationService:", "Governs Draft -> Under Review -> Published transitions & full sweep verification"),
        ("Celery Workers:", "Asynchronous Celery tasks with Redis broker for OR-Tools CP-SAT scheduler")
    ], Inches(6.7), Inches(1.4), Inches(2.75)),

    ("4. Data & Persistence Layer", "MySQL 8.x InnoDB + Redis", [
        ("Relational Core:", "MySQL 8.x InnoDB with strict SQL mode, foreign keys, utf8mb4 encoding"),
        ("Reservation Tables:", "Unique constraints on (schedule_version, faculty/room/group, weekday, slot)"),
        ("Audit Logging:", "JSONField snapshots of before_json and after_json mutation records"),
        ("Redis In-Memory:", "Redis 6.x+ powering Celery task queues and Channels WebSocket broadcast layer")
    ], Inches(9.65), Inches(1.4), Inches(2.85)),
]

for title, sub, bullets, l, t, w in layers:
    create_card(s3, l, t, w, Inches(4.3), title, WHITE, BORDER_COLOR, BLUE_ACCENT)
    
    # Subtitle in card
    st_box = s3.shapes.add_textbox(l + Inches(0.2), t + Inches(0.55), w - Inches(0.4), Inches(0.35))
    stf = st_box.text_frame
    stf.margin_left = stf.margin_top = stf.margin_right = stf.margin_bottom = 0
    stp = stf.paragraphs[0]
    stp.text = sub
    stp.font.size = Pt(10)
    stp.font.bold = True
    stp.font.color.rgb = CYAN_ACCENT

    # Bullets
    b_box = s3.shapes.add_textbox(l + Inches(0.2), t + Inches(0.95), w - Inches(0.4), Inches(3.2))
    btf = b_box.text_frame
    btf.word_wrap = True
    btf.margin_left = btf.margin_top = btf.margin_right = btf.margin_bottom = 0
    for bp, txt in bullets:
        add_bullet_point(btf, bp, txt, pt_size=9.5, space_after=4)

# Bottom Architecture Diagram / Flow Bar
flow_bar = create_card(s3, Inches(0.8), Inches(5.85), Inches(11.733), Inches(1.15), 
                       "End-to-End Request Journey Flow", NAVY_CARD, RGBColor(30, 58, 102), WHITE)
flow_box = s3.shapes.add_textbox(Inches(1.0), Inches(6.25), Inches(11.3), Inches(0.65))
ftf = flow_box.text_frame
ftf.word_wrap = True
ftf.margin_left = ftf.margin_top = ftf.margin_right = ftf.margin_bottom = 0
fp = ftf.paragraphs[0]
fp.text = "React Frontend (Drag/Click Action) ──[POST /api/timetable/validate]──> DRF API View ──> TimetableValidator (Authoritative Rules Engine)\n" \
          "                                                                                               │  (If Allowed: true)\n" \
          "React Frontend (Drop/Save Confirmation) ──[POST /api/timetable/meetings]──> TimetableReservationService ──> MySQL InnoDB Transactional Commit\n" \
          "Redis Channel Layer ◄──[Broadcast 'meeting.created']── Django Channels Consumer ◄── (Database Reservation Rows Locked & Revision Bumped)"
fp.font.size = Pt(9.5)
fp.font.name = 'Consolas'
fp.font.color.rgb = RGBColor(226, 232, 240)

print("Slide 3 generated.")

# ==============================================================================
# SLIDE 4: DATABASE DESIGN & ER DIAGRAM
# ==============================================================================
s4 = prs.slides.add_slide(blank_layout)
set_shape_bg(s4)
add_header(s4, 4, "Data Modeling", "Database Design & Entity Relationship Architecture", 
           "Comprehensive relational schema engineered in MySQL 8.x InnoDB with atomic conflict-reservation tables")

# Left Column: Domain Entity Groups (3 Stacked Cards)
c_acad = create_card(s4, Inches(0.8), Inches(1.4), Inches(5.6), Inches(1.75), 
                     "1. Academic Hierarchy & Offerings", WHITE, BORDER_COLOR, BLUE_ACCENT)
tfa = s4.shapes.add_textbox(Inches(1.0), Inches(1.85), Inches(5.2), Inches(1.2)).text_frame
tfa.word_wrap = True
tfa.margin_left = tfa.margin_top = tfa.margin_right = tfa.margin_bottom = 0
add_bullet_point(tfa, "Department 1:N Branch:", "Branch defines degree (e.g. B.Tech, MCA) & max_semesters (8, 6, 4).", pt_size=9.5, space_after=3)
add_bullet_point(tfa, "Cohort 1:N InstructionGroup:", "Instruction groups (e.g. 3A-L1, 3A-L2) represent atomic student units.", pt_size=9.5, space_after=3)
add_bullet_point(tfa, "Course 1:1 CourseDeliveryRule:", "Stores weekly_meetings and duration_slots (e.g. 2 x 3 slots for lab).", pt_size=9.5, space_after=3)
add_bullet_point(tfa, "TeachingAssignment:", "Pre-mapped binding: CourseOffering + Professor + InstructionGroup (nullable).", pt_size=9.5, space_after=3)

c_fac = create_card(s4, Inches(0.8), Inches(3.25), Inches(5.6), Inches(1.5), 
                    "2. Facilities, Users & Availability", WHITE, BORDER_COLOR, BLUE_ACCENT)
tff = s4.shapes.add_textbox(Inches(1.0), Inches(3.7), Inches(5.2), Inches(1.0)).text_frame
tff.word_wrap = True
tff.margin_left = tff.margin_top = tff.margin_right = tff.margin_bottom = 0
add_bullet_point(tff, "Campus 1:N Building 1:N Room:", "Room stores room_type (CLASSROOM, LABS) and capacity (e.g. 60).", pt_size=9.5, space_after=3)
add_bullet_point(tff, "User & Role Assignments:", "Roles: SUPER_ADMIN, BRANCH_COORDINATOR (branch-scoped), PROFESSOR.", pt_size=9.5, space_after=3)
add_bullet_point(tff, "Unavailability Models:", "ProfessorUnavailability and RoomUnavailability store weekday/date blocks.", pt_size=9.5, space_after=3)

c_res = create_card(s4, Inches(0.8), Inches(4.85), Inches(5.6), Inches(2.15), 
                    "3. Core Timetable & Conflict-Reservation Tables", WHITE, RGBColor(191, 219, 254), RED_ACCENT)
tfr = s4.shapes.add_textbox(Inches(1.0), Inches(5.3), Inches(5.2), Inches(1.6)).text_frame
tfr.word_wrap = True
tfr.margin_left = tfr.margin_top = tfr.margin_right = tfr.margin_bottom = 0
add_bullet_point(tfr, "ScheduleVersion:", "Lifecycle controller with version_no, status (DRAFT, PUBLISHED), revision.", pt_size=9.5, bold_color=RED_ACCENT, space_after=3)
add_bullet_point(tfr, "ScheduledMeeting:", "FK to ScheduleVersion, TeachingAssignment, Room; stores weekday, start_slot, duration.", pt_size=9.5, bold_color=RED_ACCENT, space_after=3)
add_bullet_point(tfr, "ProfessorSlotReservation:", "UNIQUE (schedule_version_id, professor_id, weekday, slot_no) -> Prevents faculty clash.", pt_size=9.5, bold_color=RED_ACCENT, space_after=3)
add_bullet_point(tfr, "RoomSlotReservation:", "UNIQUE (schedule_version_id, room_id, weekday, slot_no) -> Prevents room clash.", pt_size=9.5, bold_color=RED_ACCENT, space_after=3)
add_bullet_point(tfr, "GroupSlotReservation:", "UNIQUE (schedule_version_id, group_id, weekday, slot_no) -> Prevents cohort clash.", pt_size=9.5, bold_color=RED_ACCENT, space_after=3)

# Right Column: Visual ER Relationship Map (Styled Box)
c_er = create_card(s4, Inches(6.7), Inches(1.4), Inches(5.8), Inches(5.6), 
                   "Entity-Relationship Architectural Diagram", NAVY_CARD, RGBColor(30, 58, 102), WHITE)
er_box = s4.shapes.add_textbox(Inches(6.85), Inches(1.95), Inches(5.5), Inches(4.9))
etf = er_box.text_frame
etf.word_wrap = True
etf.margin_left = etf.margin_top = etf.margin_right = etf.margin_bottom = 0
ep = etf.paragraphs[0]
ep.text = """
 [ Department ] (code, name)
       │ 1:N
 [ Branch ] (code, max_semesters) ───── 1:N ──── [ CurriculumItem ]
       │ 1:N                                             │ 1:N
 [ Cohort ] (sem_no, sec, count) ────── 1:N ──── [ CourseOffering ]
       │ 1:N                                             │ 1:N
 [ InstructionGroup ] (code, size)                 [ TeachingAssignment ]
                                                         │ 1:N
 [ AcademicTerm ] ── 1:N ── [ ScheduleVersion ]          │
                                  │ 1:N                  │
                           [ ScheduledMeeting ] ◄────────┘
                           (weekday, start, dur)
                                  │
                 ┌────────────────┼────────────────┐
                 │ 1:N            │ 1:N            │ 1:N
                 ▼                ▼                ▼
     [ ProfSlotReservation ] [ RoomSlotReservation ] [ GroupSlotReservation ]
       UNIQUE(ver,prof,day,slot) UNIQUE(ver,room,day,slot) UNIQUE(ver,grp,day,slot)
                 ▲                ▲                ▲
                 │                │                │
            [ User/Prof ]     [ Room ]     [ InstructionGroup ]
"""
ep.font.size = Pt(9.5)
ep.font.name = 'Consolas'
ep.font.color.rgb = RGBColor(226, 232, 240)

print("Slide 4 generated.")

# ==============================================================================
# SLIDE 5: TIMETABLE MANAGEMENT: CORE FUNCTIONALITY
# ==============================================================================
s5 = prs.slides.add_slide(blank_layout)
set_shape_bg(s5)
add_header(s5, 5, "Core Functionality", "Timetable Management: Creation & Grid Representation", 
           "Hierarchical scheduling workflow, delivery rules, and interactive visual grid interface")

# Left Column: Management Capabilities (3 Cards)
c_rules = create_card(s5, Inches(0.8), Inches(1.4), Inches(5.6), Inches(2.6), 
                      "Institutional Rules & Slot Structure", WHITE, BORDER_COLOR, BLUE_ACCENT)
tfrules = s5.shapes.add_textbox(Inches(1.0), Inches(1.9), Inches(5.2), Inches(2.0)).text_frame
tfrules.word_wrap = True
tfrules.margin_left = tfrules.margin_top = tfrules.margin_right = tfrules.margin_bottom = 0
add_bullet_point(tfrules, "8-Slot Daily Matrix:", "4 morning slots (08:30–12:30) and 4 afternoon slots (14:00–18:00).", pt_size=10)
add_bullet_point(tfrules, "Mandatory Lunch Isolation:", "12:30–14:00 is absent from slot indexes; crossing is strictly blocked.", pt_size=10)
add_bullet_point(tfrules, "3-Credit Theory Pattern:", "Exactly 3 one-hour meetings weekly distributed on distinct weekdays.", pt_size=10)
add_bullet_point(tfrules, "4-Credit Theory Pattern:", "Exactly 4 one-hour meetings weekly across Monday through Friday.", pt_size=10)
add_bullet_point(tfrules, "2-Credit Laboratory Pattern:", "Exactly 2 meetings of 3 continuous slots (08:30-11:30 or 14:00-17:00).", pt_size=10)

c_perm = create_card(s5, Inches(0.8), Inches(4.15), Inches(5.6), Inches(2.85), 
                     "Administrative Scoping & Operations", WHITE, BORDER_COLOR, BLUE_ACCENT)
tfperm = s5.shapes.add_textbox(Inches(1.0), Inches(4.65), Inches(5.2), Inches(2.2)).text_frame
tfperm.word_wrap = True
tfperm.margin_left = tfperm.margin_top = tfperm.margin_right = tfperm.margin_bottom = 0
add_bullet_point(tfperm, "Branch-Scoped Coordinators:", "Coordinators edit only assigned branch cohorts; cross-branch access denied.", pt_size=10)
add_bullet_point(tfperm, "Super Admin Authority:", "University-wide overview across all 8+ departments with conflict inspection.", pt_size=10)
add_bullet_point(tfperm, "Fixed Professor Allocation:", "Professor is mapped to offering at curriculum setup; coordinator only schedules room & slot.", pt_size=10)
add_bullet_point(tfperm, "Selective Bulk Clear:", "Atomic endpoint /api/timetable/clear removes cohort/branch meetings cleanly.", pt_size=10)

# Right Column: Visual UI Recreation of the Timetable Planner
c_ui = create_card(s5, Inches(6.7), Inches(1.4), Inches(5.8), Inches(5.6), 
                   "Frontend Timetable Planner UI Representation", NAVY_CARD, RGBColor(30, 58, 102), WHITE)

# Mini Mock Table representing the weekly planner grid
grid_box = s5.shapes.add_textbox(Inches(6.9), Inches(1.9), Inches(5.4), Inches(4.9))
gtf = grid_box.text_frame
gtf.word_wrap = True
gtf.margin_left = gtf.margin_top = gtf.margin_right = gtf.margin_bottom = 0
gp = gtf.paragraphs[0]
gp.text = """[ Cascading Selectors: Dept: CSE | Branch: B.Tech CSE | Sem: 3 | Sec: A ]
[ Active Version: Draft Version 1 | Status: DRAFT | Room: 101 (Classroom) ]

Time Slot     Monday       Tuesday      Wednesday    Thursday     Friday
08:30–09:30   CS301-DBMS   CS303-OS     CS301-DBMS   [AVAILABLE]  CS303-OS
              Dr. Sharma   Prof. Verma  Dr. Sharma   (Green Drop) Prof. Verma
              Room 101     Room 101     Room 101                  Room 101

09:30–10:30   CS305-CN     CS301-DBMS   CS305-CN     CS305-CN     [AVAILABLE]
              Dr. Rao      Dr. Sharma   Dr. Rao      Dr. Rao
              Room 101     Room 101     Room 101     Room 101

10:30–11:30   [AVAILABLE]  [AVAILABLE]  [AVAILABLE]  [AVAILABLE]  [AVAILABLE]

11:30–12:30   [AVAILABLE]  CS303-OS     [AVAILABLE]  [AVAILABLE]  CS301-DBMS
                           Prof. Verma                            Dr. Sharma

12:30–14:00   ════════════ MANDATORY UNIVERSITY LUNCH BREAK ════════════

14:00–17:00   CS302L - DBMS Lab (Batch 3A-L1) | Dr. Sharma | Lab 1
(3 Slots)     [ 3 Continuous Slots strictly validated; Room: Computer Lab ]

17:00–18:00   [AVAILABLE]  [AVAILABLE]  [AVAILABLE]  [AVAILABLE]  [AVAILABLE]
"""
gp.font.size = Pt(8.5)
gp.font.name = 'Consolas'
gp.font.color.rgb = RGBColor(226, 232, 240)

print("Slide 5 generated.")

# ==============================================================================
# SLIDE 6: TIMETABLE GENERATION & SCHEDULING WORKFLOW
# ==============================================================================
s6 = prs.slides.add_slide(blank_layout)
set_shape_bg(s6)
add_header(s6, 6, "Execution Pipeline", "Timetable Scheduling Workflow & Validation Lifecycle", 
           "Step-by-step end-to-end pipeline from coordinator input to atomic database commit")

# Flowchart Steps (Horizontal / Grid Layout: 6 sequential steps)
steps = [
    ("Step 1: Offering Selection", "Coordinator selects Cohort (Sem 3 Sec A) & Course Offering. Fixed professor mapping (Dr. Sharma) is pre-loaded."),
    ("Step 2: Room & Slot Selection", "Coordinator chooses physical classroom/lab and targets (weekday, start_slot, duration)."),
    ("Step 3: Debounced Pre-Check", "Frontend debounces hover/drag, sending POST /api/timetable/validate or fetching availability matrix."),
    ("Step 4: Backend Constraint Sweep", "TimetableValidator verifies 11 hard rules: permissions, locks, bounds, lunch, prof/room/group clashes."),
    ("Step 5: Atomic Reservation Save", "TimetableReservationService initiates transaction.atomic(), writes scheduled_meeting & 3 reservation tables."),
    ("Step 6: Real-Time Sync & Audit", "Increments schedule revision, writes ScheduleChangeAudit JSON, and broadcasts WebSocket update to all peers.")
]

for i, (stitle, sdesc) in enumerate(steps):
    col = i % 3
    row = i // 3
    left = Inches(0.8 + col * 3.95)
    top = Inches(1.4 + row * 1.85)
    
    card = create_card(s6, left, top, Inches(3.8), Inches(1.7), 
                       stitle, WHITE, BORDER_COLOR, BLUE_ACCENT)
    
    tb = s6.shapes.add_textbox(left + Inches(0.2), top + Inches(0.55), Inches(3.4), Inches(1.05))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.text = sdesc
    p.font.size = Pt(10)
    p.font.color.rgb = TEXT_DARK

# Bottom Comparison Card: Frontend Responsibility vs Backend Responsibility
c_comp = create_card(s6, Inches(0.8), Inches(5.25), Inches(11.733), Inches(1.75), 
                     "Responsibility Separation: Frontend Experience vs Backend Authority", WHITE, BORDER_COLOR, NAVY_DEEP)

tb_fe = s6.shapes.add_textbox(Inches(1.0), Inches(5.75), Inches(5.6), Inches(1.15))
tf_fe = tb_fe.text_frame
tf_fe.word_wrap = True
tf_fe.margin_left = tf_fe.margin_top = tf_fe.margin_right = tf_fe.margin_bottom = 0
add_bullet_point(tf_fe, "Frontend Layer (UX & Immediate Feedback):", 
                 "Local schedule matrix inspection, visual drag-and-drop feedback (Green = Free, Red = Conflict), debounced tooltips with conflict descriptions, and responsive placement previews.", pt_size=10, bold_color=CYAN_ACCENT)

tb_be = s6.shapes.add_textbox(Inches(6.8), Inches(5.75), Inches(5.6), Inches(1.15))
tf_be = tb_be.text_frame
tf_be.word_wrap = True
tf_be.margin_left = tf_be.margin_top = tf_be.margin_right = tf_be.margin_bottom = 0
add_bullet_point(tf_be, "Backend Layer (Authoritative Correctness):", 
                 "Strict single-source-of-truth validation, database row locking (select_for_update), composite unique constraints on reservations, and zero trust in client state.", pt_size=10, bold_color=BLUE_ACCENT)

print("Slide 6 generated.")

# ==============================================================================
# SLIDE 7: COLLISION DETECTION: CONCEPT AND TYPES
# ==============================================================================
s7 = prs.slides.add_slide(blank_layout)
set_shape_bg(s7)
add_header(s7, 7, "Collision Architecture", "Collision Detection: Core Concept & Conflict Taxonomies", 
           "Comprehensive analysis of timetable collisions and structural conflict classifications")

# 3 Conflict Types (Cards)
types_data = [
    ("1. Faculty Collision (PROFESSOR_BUSY)", RED_ACCENT, [
        ("Institutional Rule:", "A teacher cannot conduct two classes at the same time anywhere across the entire university."),
        ("Cross-Branch Scope:", "Applies institution-wide. If Dr. Sharma is booked in B.Tech CSE at Monday 09:30, an MCA coordinator attempting to book him is immediately blocked."),
        ("Multi-Slot Blocking:", "For a 3-hour lab (Slots 1-3), the professor is completely blocked for all 3 slots across all university departments.")
    ]),
    ("2. Classroom Collision (ROOM_BUSY)", AMBER_ACCENT, [
        ("Physical Constraint:", "The same physical facility cannot be allocated to concurrent classes during overlapping periods."),
        ("Room Compatibility:", "Specialized courses require specific facilities (e.g. Computer Labs require COMPUTER_LAB; theory requires CLASSROOM)."),
        ("Capacity Protection:", "A class of 60 students cannot be scheduled into a room with capacity of 40 students (CAPACITY_INSUFFICIENT).")
    ]),
    ("3. Student / Cohort Collision (GROUP_BUSY)", BLUE_ACCENT, [
        ("Student Attendance:", "Students in the same cohort (e.g. Sem 3 Sec A) cannot attend concurrent classes or conflicting lectures."),
        ("Lab Batch Granularity:", "Cohort is partitioned into InstructionGroups (3A-L1, 3A-L2). Distinct lab groups can occupy different labs concurrently, but a theory lecture blocks all groups."),
        ("Overlapping Protection:", "Prevents scheduling elective courses or labs that overlap with mandatory cohort lectures.")
    ])
]

for i, (title, color, bullets) in enumerate(types_data):
    card = create_card(s7, Inches(0.8 + i * 3.95), Inches(1.4), Inches(3.8), Inches(3.3), 
                       title, WHITE, BORDER_COLOR, color)
    tb = s7.shapes.add_textbox(Inches(1.0 + i * 3.95), Inches(1.95), Inches(3.4), Inches(2.6))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    for b_prefix, b_text in bullets:
        add_bullet_point(tf, b_prefix, b_text, pt_size=9.5, bold_color=color, space_after=4)

# Bottom Card: Exact-Time vs Overlapping-Time Conflicts & Visual Comparison
c_vis = create_card(s7, Inches(0.8), Inches(4.85), Inches(11.733), Inches(2.15), 
                    "Exact-Time vs. Overlapping Multi-Slot Conflicts", NAVY_CARD, RGBColor(30, 58, 102), WHITE)

tb_vis = s7.shapes.add_textbox(Inches(1.0), Inches(5.35), Inches(11.3), Inches(1.55))
tf_vis = tb_vis.text_frame
tf_vis.word_wrap = True
tf_vis.margin_left = tf_vis.margin_top = tf_vis.margin_right = tf_vis.margin_bottom = 0

add_bullet_point(tf_vis, "Exact-Time Conflict:", 
                 "Occurs when two 1-hour meetings attempt to occupy the exact same slot (e.g. Monday Slot 1, 08:30–09:30) for the same professor or room.", 
                 pt_size=10, text_color=WHITE, bold_color=CYAN_ACCENT)
add_bullet_point(tf_vis, "Overlapping-Time Conflict (Multi-Slot):", 
                 "Occurs when a multi-hour class (e.g. 3-hour Lab spanning Slots 1, 2, 3) overlaps with any meeting occupying any slot in that range. For example, scheduling a theory lecture at Slot 2 collides with a Lab already occupying Slots 1–3.", 
                 pt_size=10, text_color=WHITE, bold_color=RED_ACCENT)
add_bullet_point(tf_vis, "Mathematical Range Detection:", 
                 "System computes target_slots = list(range(start_slot, start_slot + duration_slots)) and evaluates non-overlap: NOT (end_1 < start_2 OR start_1 > end_2). Every discrete slot generates an independent atomic reservation record.", 
                 pt_size=10, text_color=WHITE, bold_color=CYAN_ACCENT)

print("Slide 7 generated.")

# ==============================================================================
# SLIDE 8: REAL-TIME COLLISION DETECTION: ACTUAL IMPLEMENTATION
# ==============================================================================
s8 = prs.slides.add_slide(blank_layout)
set_shape_bg(s8)
add_header(s8, 8, "Core Engine Implementation", "Real-Time Collision Detection: Implementation & Logic", 
           "Deep-dive into TimetableValidator and TimetableReservationService source code")

# Left Column: Actual Python Code Snippet from TimetableValidator & ReservationService
c_code = create_card(s8, Inches(0.8), Inches(1.4), Inches(6.0), Inches(5.6), 
                     "Production Source Code: Collision & Reservation Engine", CODE_BG, RGBColor(51, 65, 85), CYAN_ACCENT)

tb_code = s8.shapes.add_textbox(Inches(0.95), Inches(1.95), Inches(5.7), Inches(4.9))
tfc = tb_code.text_frame
tfc.word_wrap = True
tfc.margin_left = tfc.margin_top = tfc.margin_right = tfc.margin_bottom = 0
cp = tfc.paragraphs[0]
cp.text = """# 1. Slot Range Computation & Lunch Protection
target_slots = list(range(start_slot, start_slot + duration_slots))
if start_slot <= 4 and (start_slot + duration_slots - 1) >= 5:
    conflicts.append({'type': 'LUNCH_CROSSING', 'message': 'Cannot cross lunch.'})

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
cp.font.size = Pt(8.0)
cp.font.name = 'Consolas'
cp.font.color.rgb = CODE_TEXT

# Right Column: Line-by-Line Technical Analysis & Validation Flowchart
c_flow = create_card(s8, Inches(7.0), Inches(1.4), Inches(5.5), Inches(5.6), 
                     "Technical Logic & Validation Sequence", WHITE, BORDER_COLOR, NAVY_DEEP)

tb_expl = s8.shapes.add_textbox(Inches(7.2), Inches(1.95), Inches(5.1), Inches(4.9))
tfe = tb_expl.text_frame
tfe.word_wrap = True
tfe.margin_left = tfe.margin_top = tfe.margin_right = tfe.margin_bottom = 0

add_bullet_point(tfe, "1. Target Slot Computation:", 
                 "Generates affected slot numbers [start..start+dur-1]. Rejects invalid bounds (<1 or >8).", pt_size=9.5, space_after=3)
add_bullet_point(tfe, "2. Institutional Lunch Protection:", 
                 "Blocks classes crossing from morning (slots 1..4) to afternoon (slots 5..8) across the 12:30–14:00 boundary.", pt_size=9.5, space_after=3)
add_bullet_point(tfe, "3. Lab Start Slot Restrictions:", 
                 "Enforces that 3-hour labs must start only at slots 1 (08:30), 2 (09:30), 5 (14:00), or 6 (15:00).", pt_size=9.5, space_after=3)
add_bullet_point(tfe, "4. Multi-Entity Collision Queries:", 
                 "Simultaneously queries ProfessorSlotReservation, RoomSlotReservation, and GroupSlotReservation for slot_no__in=target_slots.", pt_size=9.5, space_after=3)
add_bullet_point(tfe, "5. Capacity & Type Compatibility:", 
                 "Validates that room.capacity >= total_students and that lab courses are placed strictly in compatible laboratory types.", pt_size=9.5, space_after=3)
add_bullet_point(tfe, "6. Database Constraint Enforcement:", 
                 "Even if two coordinators bypass UI or act simultaneously, MySQL UNIQUE KEY raises IntegrityError, triggering an immediate HTTP 409 Conflict rollback.", pt_size=9.5, bold_color=RED_ACCENT, space_after=3)
add_bullet_point(tfe, "7. Real-Time WebSocket Notification:", 
                 "Upon successful commit, Channels broadcasts meeting.created event with updated revision counter to all connected coordinators.", pt_size=9.5, bold_color=GREEN_ACCENT, space_after=3)

print("Slide 8 generated.")

# ==============================================================================
# SLIDE 9: PRACTICAL EXAMPLE & CONFLICT SCENARIOS
# ==============================================================================
s9 = prs.slides.add_slide(blank_layout)
set_shape_bg(s9)
add_header(s9, 9, "Scenario Analysis", "Collision Detection: Practical Scenarios & Walkthrough", 
           "Step-by-step demonstration of conflict detection, prevention, and response handling")

# Top Row: Before Conflict vs Conflicting Attempt Tables
c_before = create_card(s9, Inches(0.8), Inches(1.4), Inches(5.6), Inches(2.7), 
                       "Scenario Initial State (Existing Schedule)", WHITE, BORDER_COLOR, BLUE_ACCENT)
tb_bef = s9.shapes.add_textbox(Inches(1.0), Inches(1.9), Inches(5.2), Inches(2.1))
tfb = tb_bef.text_frame
tfb.word_wrap = True
tfb.margin_left = tfb.margin_top = tfb.margin_right = tfb.margin_bottom = 0
bp_bef = tfb.paragraphs[0]
bp_bef.text = """Existing Timetable State (Monday):
Slot 1 (08:30 - 09:30):
 • Course: CS301 (Database Management Systems)
 • Faculty: Dr. Sharma (Computer Science)
 • Room: Room 101 (Classroom, Cap: 60)
 • Cohort: B.Tech CSE Sem 3 Sec A (60 students)

Database State:
 • ProfessorSlotReservation: (ver=1, prof=Dr. Sharma, day=1, slot=1)
 • RoomSlotReservation: (ver=1, room=Room 101, day=1, slot=1)
 • GroupSlotReservation: (ver=1, group=All Cohort, day=1, slot=1)"""
bp_bef.font.size = Pt(9.5)
bp_bef.font.name = 'Consolas'
bp_bef.font.color.rgb = TEXT_DARK

c_att = create_card(s9, Inches(6.9), Inches(1.4), Inches(5.6), Inches(2.7), 
                    "Conflicting Scheduling Attempt", WHITE, RGBColor(254, 205, 211), RED_ACCENT)
tb_att = s9.shapes.add_textbox(Inches(7.1), Inches(1.9), Inches(5.2), Inches(2.1))
tfa_sc = tb_att.text_frame
tfa_sc.word_wrap = True
tfa_sc.margin_left = tfa_sc.margin_top = tfa_sc.margin_right = tfa_sc.margin_bottom = 0
bp_att = tfa_sc.paragraphs[0]
bp_att.text = """Coordinator Scheduling Attempt (Monday):
Action: Schedule CS302L (DBMS Lab - 3 Hours)
 • Faculty: Dr. Sharma (Same Professor)
 • Requested Slot: Slot 1 (Starts at 08:30, Spans Slots 1, 2, 3)
 • Requested Room: Lab 1 (Computer Lab)

Conflict Detected:
 • Overlap Target: Slots 1, 2, 3
 • Faculty Clash: Dr. Sharma is already scheduled at Slot 1!
 • Result: Immediate Conflict Detected by Backend."""
bp_att.font.size = Pt(9.5)
bp_att.font.name = 'Consolas'
bp_att.font.color.rgb = RED_ACCENT

# Bottom Row: API Response & Final Valid Resolution
c_resp = create_card(s9, Inches(0.8), Inches(4.25), Inches(5.6), Inches(2.75), 
                     "Authoritative Backend Response Payload", CODE_BG, RGBColor(51, 65, 85), CYAN_ACCENT)
tb_resp = s9.shapes.add_textbox(Inches(0.95), Inches(4.75), Inches(5.3), Inches(2.15))
tfrp = tb_resp.text_frame
tfrp.word_wrap = True
tfrp.margin_left = tfrp.margin_top = tfrp.margin_right = tfrp.margin_bottom = 0
rp = tfrp.paragraphs[0]
rp.text = """HTTP/1.1 409 Conflict  (or 200 OK with allowed: false)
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
rp.font.size = Pt(9.5)
rp.font.name = 'Consolas'
rp.font.color.rgb = CODE_TEXT

c_res_ok = create_card(s9, Inches(6.9), Inches(4.25), Inches(5.6), Inches(2.75), 
                       "Final Valid Timetable Resolution", WHITE, RGBColor(167, 243, 208), GREEN_ACCENT)
tb_ok = s9.shapes.add_textbox(Inches(7.1), Inches(4.75), Inches(5.2), Inches(2.15))
tfok = tb_ok.text_frame
tfok.word_wrap = True
tfok.margin_left = tfok.margin_top = tfok.margin_right = tfok.margin_bottom = 0
add_bullet_point(tfok, "Conflict Resolution Action:", 
                 "Coordinator moves DBMS Lab to Monday Afternoon: Slot 5 (14:00–17:00, Slots 5, 6, 7) in Lab 1.", pt_size=10, bold_color=GREEN_ACCENT)
add_bullet_point(tfok, "Validation Sweep:", 
                 "Dr. Sharma is free at Slots 5, 6, 7; Lab 1 is free; student group 3A-L1 is free.", pt_size=10, bold_color=GREEN_ACCENT)
add_bullet_point(tfok, "Atomic Commit (HTTP 201 Created):", 
                 "Inserts ScheduledMeeting and 3 reservation rows for each slot in ProfessorSlotReservation, RoomSlotReservation, and GroupSlotReservation.", pt_size=10, bold_color=GREEN_ACCENT)
add_bullet_point(tfok, "Guaranteed Consistency:", 
                 "Both classes coexist without overlap. The timetable remains 100% mathematically consistent.", pt_size=10, bold_color=GREEN_ACCENT)

print("Slide 9 generated.")

# ==============================================================================
# SLIDE 10: TIMETABLE APPROVAL WORKFLOW
# ==============================================================================
s10 = prs.slides.add_slide(blank_layout)
set_shape_bg(s10)
add_header(s10, 10, "Governance & Approval", "Timetable Approval Workflow & Version Lifecycle", 
           "Structured state transitions, role permissions, pre-publication validation sweeps, and edit locks")

# State Lifecycle Pipeline (4 Cards in Flow)
states = [
    ("1. DRAFT STATUS", "Branch Coordinators create and edit meetings for assigned branches. Draft revisions increment on every atomic modification.", CYAN_ACCENT),
    ("2. UNDER_REVIEW", "Coordinator or Admin locks draft and submits for review. Coordinators can no longer edit; administrators perform review.", AMBER_ACCENT),
    ("3. PRE-PUBLISH SWEEP", "Automated full_sweep_validation() evaluates all scheduled meetings across all branches. Requires exactly 0 unresolved conflicts.", BLUE_ACCENT),
    ("4. PUBLISHED / ARCHIVED", "Super Admin publishes schedule. Previous published version automatically transitions to ARCHIVED. Read-only lock enforced.", GREEN_ACCENT)
]

for i, (stitle, sdesc, scolor) in enumerate(states):
    card = create_card(s10, Inches(0.8 + i * 2.95), Inches(1.4), Inches(2.8), Inches(2.3), 
                       stitle, WHITE, BORDER_COLOR, scolor)
    tb = s10.shapes.add_textbox(Inches(1.0 + i * 2.95), Inches(1.95), Inches(2.4), Inches(1.65))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.text = sdesc
    p.font.size = Pt(10)
    p.font.color.rgb = TEXT_DARK

# Left Column: Approval Business Rules & Permissions
c_gov = create_card(s10, Inches(0.8), Inches(3.9), Inches(5.6), Inches(3.1), 
                    "Governance Policies & Immutability Rules", WHITE, BORDER_COLOR, BLUE_ACCENT)
tfg = s10.shapes.add_textbox(Inches(1.0), Inches(4.4), Inches(5.2), Inches(2.5)).text_frame
tfg.word_wrap = True
tfg.margin_left = tfg.margin_top = tfg.margin_right = tfg.margin_bottom = 0
add_bullet_point(tfg, "Role-Based State Permissions:", 
                 "Branch Coordinators can create drafts and trigger submit_review(). Only Super Administrators can publish, unpublish, or send_back to draft.", pt_size=10)
add_bullet_point(tfg, "Immutability & Edit Locking:", 
                 "When status is PUBLISHED, the validator strictly rejects any modification with VERSION_LOCKED. Direct in-place mutation is prohibited.", pt_size=10)
add_bullet_point(tfg, "Rejection & Reapproval Workflow:", 
                 "If an administrator finds issues, send_back() transitions version back to DRAFT with an audit-logged rejection reason for coordinator revision.", pt_size=10)
add_bullet_point(tfg, "Emergency Rollback (Unpublish):", 
                 "Super Admin can unpublish an active schedule back to DRAFT if emergency institutional rescheduling is required.", pt_size=10)

# Right Column: Endpoints & Service Implementation Code
c_api = create_card(s10, Inches(6.9), Inches(3.9), Inches(5.6), Inches(3.1), 
                    "Lifecycle Service Implementation & Endpoints", CODE_BG, RGBColor(51, 65, 85), CYAN_ACCENT)
tb_api = s10.shapes.add_textbox(Inches(7.1), Inches(4.4), Inches(5.2), Inches(2.5))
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

print("Slide 10 generated.")

# ==============================================================================
# SLIDE 11: IMPLEMENTATION HIGHLIGHTS AND TESTING
# ==============================================================================
s11 = prs.slides.add_slide(blank_layout)
set_shape_bg(s11)
add_header(s11, 11, "Verification & Quality", "Implementation Highlights & Automated Test Suite", 
           "Comprehensive testing verification across unit, constraint, integration, and concurrency scenarios")

# Left Column: Implementation Milestones Achieved (Card)
c_mile = create_card(s11, Inches(0.8), Inches(1.4), Inches(5.6), Inches(5.6), 
                     "Architectural Implementation Milestones", WHITE, BORDER_COLOR, BLUE_ACCENT)
tfm = s11.shapes.add_textbox(Inches(1.0), Inches(1.95), Inches(5.2), Inches(4.9)).text_frame
tfm.word_wrap = True
tfm.margin_left = tfm.margin_top = tfm.margin_right = tfm.margin_bottom = 0

add_bullet_point(tfm, "Authoritative Services Architecture:", 
                 "Decoupled business logic into TimetableValidator, TimetableReservationService, and TimetablePublicationService, ensuring zero logic leak into views or UI.", pt_size=10)
add_bullet_point(tfm, "Atomic Reservation Concurrency:", 
                 "Utilized select_for_update() and transaction.atomic() to ensure race-condition immunity against simultaneous multi-user saves.", pt_size=10)
add_bullet_point(tfm, "WebSockets & Revision Counters:", 
                 "Integrated Django Channels and Redis to push real-time meeting updates, conflict notices, and monotonic revision increments.", pt_size=10)
add_bullet_point(tfm, "OR-Tools CP-SAT Optimizer:", 
                 "Implemented automated scheduling engine evaluating hard and soft constraints, computing quality scores (0-100), and staging proposals.", pt_size=10)
add_bullet_point(tfm, "Role-Based Security & Audit Logs:", 
                 "Branch-scoped permissions and JSON-based change audits capturing user, before_state, and after_state for all operations.", pt_size=10)

# Right Column: Automated Test Suite & Test Case Matrix
c_test = create_card(s11, Inches(6.9), Inches(1.4), Inches(5.6), Inches(5.6), 
                     "Verified Test Cases & Empirical Results", WHITE, RGBColor(167, 243, 208), GREEN_ACCENT)
tft = s11.shapes.add_textbox(Inches(7.1), Inches(1.95), Inches(5.2), Inches(4.9)).text_frame
tft.word_wrap = True
tft.margin_left = tft.margin_top = tft.margin_right = tft.margin_bottom = 0

add_bullet_point(tft, "Test Case 1 (Free Slot Validation):", 
                 "POST /api/timetable/validate for available slot -> returns HTTP 200 OK, allowed: true, 0 conflicts. (PASSED)", pt_size=9.5, bold_color=GREEN_ACCENT, space_after=3)
add_bullet_point(tft, "Test Case 2 (Faculty Collision):", 
                 "Attempting to schedule occupied professor -> returns allowed: false with PROFESSOR_BUSY conflict. (PASSED)", pt_size=9.5, bold_color=GREEN_ACCENT, space_after=3)
add_bullet_point(tft, "Test Case 3 (Lunch Crossing Block):", 
                 "Scheduling meeting across slots 4 to 5 (12:30–14:00) -> returns LUNCH_CROSSING rejection. (PASSED)", pt_size=9.5, bold_color=GREEN_ACCENT, space_after=3)
add_bullet_point(tft, "Test Case 4 (Atomic Reservation Insert):", 
                 "Saving meeting creates rows in ProfessorSlotReservation, RoomSlotReservation, GroupSlotReservation. (PASSED)", pt_size=9.5, bold_color=GREEN_ACCENT, space_after=3)
add_bullet_point(tft, "Test Case 5 (Concurrent Save 409 Conflict):", 
                 "Simultaneous booking triggers MySQL unique constraint -> raises ConflictException (HTTP 409 Conflict). (PASSED)", pt_size=9.5, bold_color=GREEN_ACCENT, space_after=3)
add_bullet_point(tft, "Test Case 6 (Pre-Publication Sweep):", 
                 "Publishing with unresolved clashes returns HTTP 422 Unprocessable Entity; publishing clean version succeeds. (PASSED)", pt_size=9.5, bold_color=GREEN_ACCENT, space_after=3)
add_bullet_point(tft, "Test Case 7 (Rejection & Rollback):", 
                 "send_back_to_draft() successfully returns Under Review schedule to Draft with audit reason logged. (PASSED)", pt_size=9.5, bold_color=GREEN_ACCENT, space_after=3)

print("Slide 11 generated.")

# ==============================================================================
# SLIDE 12: CONCLUSION AND FUTURE SCOPE
# ==============================================================================
s12 = prs.slides.add_slide(blank_layout)
set_shape_bg(s12, NAVY_DEEP)

# Geometric Decorative Accents
acc_s12 = s12.shapes.add_shape(MSO_SHAPE.RIGHT_TRIANGLE, Inches(0), Inches(0), Inches(3.5), Inches(7.5))
acc_s12.fill.solid()
acc_s12.fill.fore_color.rgb = NAVY_CARD
acc_s12.line.color.rgb = NAVY_CARD

# Header
tb_c = s12.shapes.add_textbox(Inches(1.0), Inches(0.5), Inches(11.3), Inches(1.2))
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

# Left Card: Summary of Project Accomplishments
c_sum = create_card(s12, Inches(1.0), Inches(1.8), Inches(5.4), Inches(4.3), 
                    "Summary of Accomplishments", NAVY_CARD, RGBColor(30, 58, 102), CYAN_ACCENT)
tfs = s12.shapes.add_textbox(Inches(1.2), Inches(2.3), Inches(5.0), Inches(3.6)).text_frame
tfs.word_wrap = True
tfs.margin_left = tfs.margin_top = tfs.margin_right = tfs.margin_bottom = 0

add_bullet_point(tfs, "Guaranteed Conflict Elimination:", 
                 "Eliminated timetable clashes through database-enforced atomic reservations across professors, rooms, and cohorts.", pt_size=10, text_color=WHITE, bold_color=CYAN_ACCENT)
add_bullet_point(tfs, "Institutional Policy Compliance:", 
                 "Strictly enforced 12:30–14:00 lunch break isolation, 3-hour lab continuity, capacity constraints, and contact hours.", pt_size=10, text_color=WHITE, bold_color=CYAN_ACCENT)
add_bullet_point(tfs, "Robust Approval & Governance:", 
                 "Engineered formal Draft -> Review -> Publish lifecycle with automated full-sweep validation and full audit logging.", pt_size=10, text_color=WHITE, bold_color=CYAN_ACCENT)
add_bullet_point(tfs, "Real-Time Collaborative UX:", 
                 "Delivered responsive React frontend with WebSocket revision synchronization and immediate drag-and-drop conflict feedback.", pt_size=10, text_color=WHITE, bold_color=CYAN_ACCENT)

# Right Card: Realistic Future Improvements
c_fut = create_card(s12, Inches(6.8), Inches(1.8), Inches(5.5), Inches(4.3), 
                    "Realistic Future Enhancements", NAVY_CARD, RGBColor(30, 58, 102), CYAN_ACCENT)
tffu = s12.shapes.add_textbox(Inches(7.0), Inches(2.3), Inches(5.1), Inches(3.6)).text_frame
tffu.word_wrap = True
tffu.margin_left = tffu.margin_top = tffu.margin_right = tffu.margin_bottom = 0

add_bullet_point(tffu, "Dynamic Substitution Engine:", 
                 "Automated real-time substitute faculty recommendation when an assigned professor files approved medical/personal leave.", pt_size=10, text_color=WHITE, bold_color=CYAN_ACCENT)
add_bullet_point(tffu, "Student Elective Clashing Matrix:", 
                 "Integration of student elective choice distributions to automatically prevent cross-elective clashing for enrolled students.", pt_size=10, text_color=WHITE, bold_color=CYAN_ACCENT)
add_bullet_point(tffu, "Mobile Progressive Web App (PWA):", 
                 "Role-specific responsive mobile views for faculty and students with real-time class schedule change push notifications.", pt_size=10, text_color=WHITE, bold_color=CYAN_ACCENT)
add_bullet_point(tffu, "Room Utilization Analytics:", 
                 "Institutional heatmaps evaluating weekly room occupancy rates and energy-efficient classroom consolidation.", pt_size=10, text_color=WHITE, bold_color=CYAN_ACCENT)

# Bottom Thank You & Q&A Banner
c_ty = s12.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.0), Inches(6.3), Inches(11.3), Inches(0.8))
c_ty.fill.solid()
c_ty.fill.fore_color.rgb = BLUE_ACCENT
c_ty.line.color.rgb = BLUE_ACCENT
ty_tf = c_ty.text_frame
ty_p = ty_tf.paragraphs[0]
ty_p.text = "THANK YOU!  |  QUESTIONS & DISCUSSION INVITED"
ty_p.font.size = Pt(13)
ty_p.font.bold = True
ty_p.font.color.rgb = WHITE
ty_p.alignment = PP_ALIGN.CENTER

print("Slide 12 generated.")

# Save presentation
output_path = "smart_timetable_presentation.pptx"
prs.save(output_path)
print(f"Presentation successfully generated and saved to {output_path}")
