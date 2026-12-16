import pptx
from pptx.util import Inches, Pt

prs = pptx.Presentation("smart_timetable_presentation.pptx")

print("=== CHECKING SLIDE HEADERS & FOOTERS CONSISTENCY ===")
for i, slide in enumerate(prs.slides):
    slide_num = i + 1
    # Check if header textbox exists (for slides 2-11)
    tboxes = [s for s in slide.shapes if s.has_text_frame]
    print(f"Slide {slide_num:02d}: {len(slide.shapes):2d} total shapes, {len(tboxes):2d} text frames")

print("\n=== SLIDE 4 ER ENTITY AUDIT ===")
s4 = prs.slides[3]
er_entities = []
for s in s4.shapes:
    if s.has_text_frame:
        txt = s.text_frame.text.strip()
        if txt in ["Department", "Branch", "Cohort", "InstructionGroup", "Course", "CurriculumItem", "CourseOffering", "TeachingAssignment", "ScheduleVersion", "ScheduledMeeting", "ProfSlotReservation", "RoomSlotReservation", "GroupSlotReservation"]:
            er_entities.append(f"{txt} @ ({s.left/Inches(1):.2f}\", {s.top/Inches(1):.2f}\", {s.width/Inches(1):.2f}\" x {s.height/Inches(1):.2f}\")")

for ent in er_entities:
    print("  Entity Box:", ent)

print("\n=== SLIDE 5 TABLE AUDIT ===")
s5 = prs.slides[4]
tables = [s.table for s in s5.shapes if s.has_table]
if tables:
    tbl = tables[0]
    print(f"Table Found: {len(tbl.rows)} rows x {len(tbl.columns)} columns")
    for r_idx in range(len(tbl.rows)):
        row_txt = [tbl.cell(r_idx, c_idx).text.replace('\n', ' ') for c_idx in range(len(tbl.columns))]
        print(f"  Row {r_idx}: {' | '.join(row_txt)}")
else:
    print("WARNING: Table not found on Slide 5!")
