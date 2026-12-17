import pptx
from pptx.util import Inches

prs = pptx.Presentation("smart_timetable_presentation.pptx")

for s_idx in [6, 9]: # Slides 7 and 10 (0-indexed)
    slide = prs.slides[s_idx]
    slide_num = s_idx + 1
    print(f"\n==================== SLIDE {slide_num} ====================")
    for s in slide.shapes:
        if s.has_text_frame and s.text_frame.text.strip():
            w = s.width / Inches(1)
            h = s.height / Inches(1)
            top = s.top / Inches(1)
            left = s.left / Inches(1)
            text_lines = s.text_frame.text.strip().split('\n')
            title = text_lines[0]
            print(f"Shape: '{title[:40]}' @ top={top:.2f}\", left={left:.2f}\", w={w:.2f}\", h={h:.2f}\" | {len(text_lines)} lines, {len(s.text_frame.text)} chars")
            for line in text_lines[:4]:
                print(f"   | {line[:70]}")
            if len(text_lines) > 4:
                print(f"   | ... ({len(text_lines)-4} more lines)")
