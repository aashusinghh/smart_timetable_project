import pptx

prs = pptx.Presentation("smart_timetable_presentation.pptx")
print("=== SLIDE-BY-SLIDE PARAGRAPH FONT SIZE AUDIT ===")

for i, slide in enumerate(prs.slides):
    slide_num = i + 1
    font_sizes = []
    for s in slide.shapes:
        if s.has_text_frame:
            for p in s.text_frame.paragraphs:
                if p.font.size:
                    font_sizes.append(p.font.size.pt)
                for r in p.runs:
                    if r.font.size:
                        font_sizes.append(r.font.size.pt)
        elif s.has_table:
            for row in s.table.rows:
                for cell in row.cells:
                    for p in cell.text_frame.paragraphs:
                        if p.font.size:
                            font_sizes.append(p.font.size.pt)
                        for r in p.runs:
                            if r.font.size:
                                font_sizes.append(r.font.size.pt)
    
    if font_sizes:
        min_sz = min(font_sizes)
        max_sz = max(font_sizes)
        avg_sz = sum(font_sizes) / len(font_sizes)
        print(f"Slide {slide_num:02d}: Min={min_sz:4.1f}pt | Max={max_sz:4.1f}pt | Avg={avg_sz:4.1f}pt (Samples: {len(font_sizes)})")
