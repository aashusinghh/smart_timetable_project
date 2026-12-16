import pptx
from pptx.util import Inches

prs = pptx.Presentation("smart_timetable_presentation.pptx")
s4 = prs.slides[3]
print("=== SLIDE 4 TEXT SHAPES ===")
for s in s4.shapes:
    if s.has_text_frame and s.text_frame.text:
        first_line = s.text_frame.text.split('\n')[0]
        print(f"{first_line:35s} @ ({s.left/Inches(1):.2f}\", {s.top/Inches(1):.2f}\", {s.width/Inches(1):.2f}\" x {s.height/Inches(1):.2f}\")")
