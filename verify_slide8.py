import pptx
from pptx.util import Inches

prs = pptx.Presentation("smart_timetable_presentation.pptx")
s8 = prs.slides[7] # 0-indexed slide 8

print("=== SLIDE 8 INSPECTION ===")
for s in s8.shapes:
    if s.has_text_frame and s.text_frame.text.strip():
        w = s.width / Inches(1)
        h = s.height / Inches(1)
        top = s.top / Inches(1)
        left = s.left / Inches(1)
        lines = [line.strip() for line in s.text_frame.text.strip().split('\n') if line.strip()]
        print(f"Shape @ ({left:.2f}\", {top:.2f}\", {w:.2f}\" x {h:.2f}\"): {len(lines)} lines")
        for line in lines:
            print(f"   -> {line[:80]}")

print("\n=== FOOTER INSPECTION ACROSS ALL SLIDES ===")
for i, slide in enumerate(prs.slides):
    # Find footer
    footers = [s.text_frame.text for s in slide.shapes if s.has_text_frame and "Presentation" in s.text_frame.text]
    if footers:
        print(f"Slide {i+1:02d}: {footers[0]}")
