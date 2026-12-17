import pptx
from pptx.util import Inches

prs = pptx.Presentation("smart_timetable_presentation.pptx")

print("=== CHECKING ALL TEXT FRAMES FOR POTENTIAL OVERFLOW ===")
for i, slide in enumerate(prs.slides):
    slide_num = i + 1
    overflow_warnings = []
    for s in slide.shapes:
        if s.has_text_frame:
            tf = s.text_frame
            total_chars = len(tf.text)
            para_count = len(tf.paragraphs)
            w_in = s.width / Inches(1)
            h_in = s.height / Inches(1)
            
            # Rough estimation: characters per square inch at ~13-15pt is ~45-55 chars/sq in
            area = w_in * h_in
            if area > 0:
                char_density = total_chars / area
                # If char density > 50 for normal text or > 75 for code/table, it might overflow
                if char_density > 65 and total_chars > 100:
                    first_line = tf.text.split('\n')[0][:30]
                    overflow_warnings.append(f"Shape '{first_line}...' (w={w_in:.2f}\", h={h_in:.2f}\", chars={total_chars}, density={char_density:.1f})")

    if overflow_warnings:
        print(f"Slide {slide_num:02d} potential overflow:")
        for w in overflow_warnings:
            print("   ->", w)
    else:
        print(f"Slide {slide_num:02d}: Clean density.")
