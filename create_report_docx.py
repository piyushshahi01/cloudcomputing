"""
Converts Project_Report.md and visual assets into a formal academic Microsoft Word (.docx) report.
"""
import os
import re
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for margin_name, val in [('w:top', top), ('w:bottom', bottom), ('w:left', left), ('w:right', right)]:
        node = OxmlElement(margin_name)
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def build_docx_report():
    doc = Document()
    
    # Page setup - 1 inch margins
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
        
    # Styles setup
    style_normal = doc.styles['Normal']
    font = style_normal.font
    font.name = 'Calibri'
    font.size = Pt(11)
    font.color.rgb = RGBColor(0x22, 0x22, 0x22)
    style_normal.paragraph_format.line_spacing = 1.15
    style_normal.paragraph_format.space_after = Pt(6)

    # ------------------- TITLE / COVER SECTION -------------------
    title_p = doc.add_paragraph()
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title_run = title_p.add_run("Design and Development of a Digital Image Processing Application for Real-World Traffic Sign Detection and Segmentation\n")
    title_run.bold = True
    title_run.font.size = Pt(20)
    title_run.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A) # Deep Navy

    sub_p = doc.add_paragraph()
    sub_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sub_run = sub_p.add_run("Final Academic Capstone Project Report • Digital Image Processing (DIP)\n")
    sub_run.bold = True
    sub_run.font.size = Pt(12)
    sub_run.font.color.rgb = RGBColor(0x47, 0x55, 0x69)

    doc.add_paragraph()

    # Meta Table
    meta_table = doc.add_table(rows=5, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_data = [
        ("Course / Subject:", "Digital Image Processing (DIP)"),
        ("Project Domain:", "Computer Vision & Advanced Driver Assistance Systems (ADAS)"),
        ("Technologies:", "Python 3.14, OpenCV 5.0, Streamlit, NumPy, Matplotlib"),
        ("Team Members:", "Piyush Shahi [Lead], Nandini Mishra, Keshavi Garg, Nitish Kumar, Vishnu"),
        ("Submission Date:", "November 2026 • CSE Department")
    ]
    for i, (label, val) in enumerate(meta_data):
        row = meta_table.rows[i]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(2.2)
        c1.width = Inches(4.3)
        c0.paragraphs[0].add_run(label).bold = True
        c1.paragraphs[0].add_run(val)
        set_cell_background(c0, "F1F5F9")
        set_cell_background(c1, "FFFFFF")
        set_cell_margins(c0, top=80, bottom=80, left=120, right=120)
        set_cell_margins(c1, top=80, bottom=80, left=120, right=120)

    doc.add_page_break()

    # ------------------- BODY CONTENT -------------------
    with open("Project_Report.md", "r", encoding="utf-8") as f:
        md_text = f.read()

    lines = md_text.splitlines()
    i = 0
    in_table = False
    table_lines = []

    # Map markdown image placeholders or sections to images
    image_map = {
        "detection_results_showcase.png": ("Figure 1: End-to-end detection results on comprehensive road scene with zero false positives.", "report_assets/detection_results_showcase.png"),
        "pipeline_stages_grid.png": ("Figure 2: Sequential digital image processing stages from raw RGB to final annotated HUD output.", "report_assets/pipeline_stages_grid.png"),
        "color_histograms.png": ("Figure 3: 3-Channel RGB vs HSV pixel intensity histograms.", "report_assets/color_histograms.png"),
        "hsv_chromaticity_analysis.png": ("Figure 4: Calibrated 2D Hue-Saturation Chromaticity Scatter showing discrete cluster separation.", "report_assets/hsv_chromaticity_analysis.png"),
        "hue_1d_distribution.png": ("Figure 5: 1D Hue Density Profiles for Red, Blue, and Yellow decision intervals.", "report_assets/hue_1d_distribution.png"),
        "edge_operators_comparison.png": ("Figure 6: Spatial and frequency gradient comparison across Sobel, Laplacian, and Canny detectors.", "report_assets/edge_operators_comparison.png")
    }

    inserted_images = set()

    while i < len(lines):
        line = lines[i].strip()

        # Check for markdown table
        if line.startswith("|") and line.endswith("|"):
            table_lines.append(line)
            i += 1
            continue
        elif table_lines:
            # Process table
            rows = [r.strip().strip("|").split("|") for r in table_lines if not re.match(r"^\|[\s\-:]+\|$", r.strip())]
            if len(rows) > 0:
                t = doc.add_table(rows=len(rows), cols=len(rows[0]))
                t.alignment = WD_TABLE_ALIGNMENT.CENTER
                for r_idx, row in enumerate(rows):
                    for c_idx, cell_txt in enumerate(row):
                        cell = t.cell(r_idx, c_idx)
                        p = cell.paragraphs[0]
                        run = p.add_run(cell_txt.strip())
                        if r_idx == 0:
                            run.bold = True
                            set_cell_background(cell, "1E3A8A")
                            run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                        else:
                            bg = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
                            set_cell_background(cell, bg)
                        set_cell_margins(cell, top=80, bottom=80, left=120, right=120)
            table_lines = []
            doc.add_paragraph()

        if not line:
            i += 1
            continue

        # Skip raw YAML frontmatter / cover lines already in title
        if line.startswith("# ") and i < 15:
            i += 1
            continue
        if line.startswith("**Course Title:**") or line.startswith("**Project Category:**") or line.startswith("**Team Members:**"):
            i += 1
            continue
        if re.match(r"^\d+\.\s+\*Member", line) or line.startswith("**Date:**") or line.startswith("**Institution:**") or line == "---":
            i += 1
            continue

        # Headings
        if line.startswith("# "):
            h = doc.add_heading(line[2:], level=1)
            h.paragraph_format.space_before = Pt(14)
            h.paragraph_format.space_after = Pt(6)
        elif line.startswith("## "):
            h = doc.add_heading(line[3:], level=1)
            h.paragraph_format.space_before = Pt(12)
            h.paragraph_format.space_after = Pt(4)
            # Insert relevant images after certain sections
            txt_lower = line.lower()
            if "results" in txt_lower and "detection_results_showcase.png" not in inserted_images:
                if os.path.exists("report_assets/detection_results_showcase.png"):
                    doc.add_paragraph()
                    doc.add_picture("report_assets/detection_results_showcase.png", width=Inches(6.0))
                    cap = doc.add_paragraph()
                    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    r_cap = cap.add_run("Figure 1: End-to-end detection results on comprehensive road scene with zero false positives.")
                    r_cap.italic = True
                    r_cap.font.size = Pt(9.5)
                    inserted_images.add("detection_results_showcase.png")
            elif "architecture" in txt_lower and "pipeline_stages_grid.png" not in inserted_images:
                if os.path.exists("report_assets/pipeline_stages_grid.png"):
                    doc.add_paragraph()
                    doc.add_picture("report_assets/pipeline_stages_grid.png", width=Inches(6.0))
                    cap = doc.add_paragraph()
                    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    r_cap = cap.add_run("Figure 2: Sequential digital image processing stages from raw RGB to final annotated HUD output.")
                    r_cap.italic = True
                    r_cap.font.size = Pt(9.5)
                    inserted_images.add("pipeline_stages_grid.png")
            elif "color space" in txt_lower and "hsv_chromaticity_analysis.png" not in inserted_images:
                if os.path.exists("report_assets/hsv_chromaticity_analysis.png"):
                    doc.add_paragraph()
                    doc.add_picture("report_assets/hsv_chromaticity_analysis.png", width=Inches(6.0))
                    cap = doc.add_paragraph()
                    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    r_cap = cap.add_run("Figure 4: Calibrated 2D Hue-Saturation Chromaticity Scatter showing discrete cluster separation.")
                    r_cap.italic = True
                    r_cap.font.size = Pt(9.5)
                    inserted_images.add("hsv_chromaticity_analysis.png")
            elif "edge" in txt_lower and "edge_operators_comparison.png" not in inserted_images:
                if os.path.exists("report_assets/edge_operators_comparison.png"):
                    doc.add_paragraph()
                    doc.add_picture("report_assets/edge_operators_comparison.png", width=Inches(6.0))
                    cap = doc.add_paragraph()
                    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    r_cap = cap.add_run("Figure 6: Spatial and frequency gradient comparison across Sobel, Laplacian, and Canny detectors.")
                    r_cap.italic = True
                    r_cap.font.size = Pt(9.5)
                    inserted_images.add("edge_operators_comparison.png")
        elif line.startswith("### "):
            h = doc.add_heading(line[4:], level=2)
            h.paragraph_format.space_before = Pt(8)
            h.paragraph_format.space_after = Pt(2)
        elif line.startswith("#### "):
            h = doc.add_heading(line[5:], level=3)
            h.paragraph_format.space_before = Pt(6)
            h.paragraph_format.space_after = Pt(2)
        elif line.startswith("* ") or line.startswith("- "):
            p = doc.add_paragraph(style='List Bullet')
            # Format bold text
            parts = re.split(r'(\*\*.*?\*\*)', line[2:])
            for part in parts:
                if part.startswith("**") and part.endswith("**"):
                    p.add_run(part[2:-2]).bold = True
                else:
                    p.add_run(part)
        elif re.match(r"^\d+\.\s+", line):
            num_match = re.match(r"^(\d+\.)\s+(.*)", line)
            p = doc.add_paragraph(style='List Number')
            parts = re.split(r'(\*\*.*?\*\*)', num_match.group(2))
            for part in parts:
                if part.startswith("**") and part.endswith("**"):
                    p.add_run(part[2:-2]).bold = True
                else:
                    p.add_run(part)
        else:
            p = doc.add_paragraph()
            parts = re.split(r'(\*\*.*?\*\*|\*.*?\*|`.*?`)', line)
            for part in parts:
                if part.startswith("**") and part.endswith("**"):
                    p.add_run(part[2:-2]).bold = True
                elif part.startswith("*") and part.endswith("*"):
                    p.add_run(part[1:-1]).italic = True
                elif part.startswith("`") and part.endswith("`"):
                    r = p.add_run(part[1:-1])
                    r.font.name = 'Consolas'
                    r.font.size = Pt(9.5)
                    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
                else:
                    p.add_run(part)

        i += 1

    output_path = "Project_Report.docx"
    doc.save(output_path)
    print(f"[✓] Academic Word report successfully created: {output_path} ({os.path.getsize(output_path)/1024:.1f} KB)")

if __name__ == "__main__":
    build_docx_report()
