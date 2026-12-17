import pptx
from pptx.util import Inches

prs = pptx.Presentation("smart_timetable_presentation_final.pptx")
print("Total Slides:", len(prs.slides))

slide_width = prs.slide_width
slide_height = prs.slide_height
print(f"Slide Size: {slide_width/Inches(1):.3f} x {slide_height/Inches(1):.3f} inches (16:9 widescreen)")

issues = []
for i, slide in enumerate(prs.slides):
    slide_num = i + 1
    shape_count = len(slide.shapes)
    tables = [s for s in slide.shapes if s.has_table]
    text_boxes = [s for s in slide.shapes if s.has_text_frame]
    
    # Check boundaries of all shapes
    for shape in slide.shapes:
        r = shape.left + shape.width
        b = shape.top + shape.height
        if r > slide_width + Inches(0.01):
            issues.append(f"Slide {slide_num}: Shape {shape.name} exceeds right boundary ({r/Inches(1):.2f} > {slide_width/Inches(1):.2f})")
        if b > slide_height + Inches(0.01):
            issues.append(f"Slide {slide_num}: Shape {shape.name} exceeds bottom boundary ({b/Inches(1):.2f} > {slide_height/Inches(1):.2f})")
        if shape.left < -Inches(0.01):
            issues.append(f"Slide {slide_num}: Shape {shape.name} exceeds left boundary ({shape.left/Inches(1):.2f} < 0)")
        if shape.top < -Inches(0.01):
            issues.append(f"Slide {slide_num}: Shape {shape.name} exceeds top boundary ({shape.top/Inches(1):.2f} < 0)")

    print(f"Slide {slide_num:02d}: {shape_count:2d} shapes | {len(tables)} tables | {len(text_boxes)} text frames")

if issues:
    print("\nBOUNDS VIOLATIONS FOUND:")
    for iss in issues:
        print(" -", iss)
else:
    print("\nPERFECT: All shapes across all 12 slides stay 100% within slide boundaries!")
