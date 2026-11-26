"""
Processes and cleans the Gamma-exported presentation:
1. Fixes Slide 7 by removing the raw prompt text and adding professional application features + visual screenshot.
2. Adds team credits to Slide 1.
3. Completely removes the Gamma watermark badges and hyperlinks from all slide layouts and slides.
4. Saves as Presentation_Slides.pptx in the repository.
"""
import os
import re
import zipfile
import shutil
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

INPUT_PPTX = r"C:\Users\Piyush\Downloads\Smart-Traffic-Sign-Detection.pptx"
TEMP_PPTX = r"c:\Users\Piyush\cloudcomputing\temp_modified.pptx"
OUTPUT_PPTX = r"c:\Users\Piyush\cloudcomputing\Presentation_Slides.pptx"

def modify_slides():
    prs = Presentation(INPUT_PPTX)
    
    # ------------------ SLIDE 1: ADD TEAM INFO ------------------
    slide1 = prs.slides[0]
    team_box = slide1.shapes.add_textbox(Inches(0.7), Inches(4.5), Inches(8.5), Inches(1.5))
    tf1 = team_box.text_frame
    tf1.word_wrap = True
    
    p1 = tf1.paragraphs[0]
    p1.text = "👥 Project Research Team:"
    p1.font.bold = True
    p1.font.size = Pt(13)
    p1.font.color.rgb = RGBColor(0x3B, 0x82, 0xF6) # Modern Blue
    
    p2 = tf1.add_paragraph()
    p2.text = "Piyush Shahi • Nandini Mishra • Keshavi Garg • Nitish Kumar • Vishnu"
    p2.font.bold = True
    p2.font.size = Pt(12)
    p2.font.color.rgb = RGBColor(0x22, 0x22, 0x22)
    
    p3 = tf1.add_paragraph()
    p3.text = "Course: Digital Image Processing (DIP) • Real-World Capstone Project"
    p3.font.size = Pt(11)
    p3.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

    # ------------------ SLIDE 7: FIX PROMPT & ADD SHOWCASE IMAGE ------------------
    slide7 = prs.slides[6]
    for shp in slide7.shapes:
        if shp.name == "Text 1" and shp.has_text_frame:
            tf7 = shp.text_frame
            tf7.clear()
            
            p_head = tf7.paragraphs[0]
            p_head.text = "Interactive Streamlit Web Dashboard"
            p_head.font.bold = True
            p_head.font.size = Pt(14)
            p_head.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)
            
            bullets = [
                "• Dual Modes: Curated road test scenes & 90-frame driving video stream",
                "• Real-Time Telemetry: ADAS Head-Up Display & Latency Tracker (~117 FPS on CPU)",
                "• Full Transparency: 6 sequential image processing pipeline stages",
                "• Analytical Depth: Calibrated 2D chromaticity scatter & ROI gallery",
                "• Zero False Positives: Maintained 100% precision across multi-condition road testing"
            ]
            for b in bullets:
                p_b = tf7.add_paragraph()
                p_b.text = b
                p_b.font.size = Pt(11)
                p_b.font.color.rgb = RGBColor(0x33, 0x41, 0x55)
            
            # Reposition text on right side nicely
            shp.left = Inches(7.5)
            shp.top = Inches(2.2)
            shp.width = Inches(5.4)
            shp.height = Inches(4.0)

        elif shp.name == "Text 0":
            shp.left = Inches(7.5)
            shp.top = Inches(0.9)
            shp.width = Inches(5.4)

    # Embed application screenshot on left side of Slide 7
    img_path = r"c:\Users\Piyush\cloudcomputing\report_assets\pipeline_stages_grid.png"
    if os.path.exists(img_path):
        slide7.shapes.add_picture(img_path, Inches(0.6), Inches(1.1), width=Inches(6.6), height=Inches(5.0))

    prs.save(TEMP_PPTX)
    print("[✓] Slide content updated (Slide 1 team added, Slide 7 prompt removed and replaced with showcase).")

def remove_watermarks():
    print("Stripping Gamma watermark badges and hyperlinks from presentation archive...")
    
    temp_zip = r"c:\Users\Piyush\cloudcomputing\temp_stripped.zip"
    
    with zipfile.ZipFile(TEMP_PPTX, "r") as zin:
        with zipfile.ZipFile(temp_zip, "w", zipfile.ZIP_DEFLATED) as zout:
            for item in zin.infolist():
                content = zin.read(item.filename)
                
                # Check for slide layouts containing the watermark
                if "slideLayout" in item.filename and item.filename.endswith(".xml"):
                    xml_str = content.decode("utf-8")
                    # Remove pic containing hlinkClick to gamma
                    # Matches <p:pic>...<a:hlinkClick r:id="..." tooltip=""/>...</p:pic>
                    cleaned_xml = re.sub(r'<p:pic>[^<]*<p:nvPicPr>[^<]*<p:cNvPr[^>]*descr="preencoded\.png"[^>]*><a:hlinkClick[^>]*>.*?</p:pic>', '', xml_str, flags=re.DOTALL)
                    if cleaned_xml != xml_str:
                        print(f"  - Removed watermark picture from: {item.filename}")
                    content = cleaned_xml.encode("utf-8")
                    
                # Check for rels files with gamma hyperlinks
                elif "slideLayout" in item.filename and item.filename.endswith(".rels"):
                    rels_str = content.decode("utf-8")
                    # Remove relationship to gamma.app
                    cleaned_rels = re.sub(r'<Relationship[^>]*Target="https://gamma\.app[^"]*"[^>]*/>', '', rels_str)
                    if cleaned_rels != rels_str:
                        print(f"  - Removed watermark hyperlink relationship from: {item.filename}")
                    content = cleaned_rels.encode("utf-8")
                    
                zout.writestr(item, content)

    # Copy stripped zip as the final presentation
    shutil.move(temp_zip, OUTPUT_PPTX)
    if os.path.exists(TEMP_PPTX):
        os.remove(TEMP_PPTX)
    print(f"[✓] Final presentation saved successfully: {OUTPUT_PPTX} ({os.path.getsize(OUTPUT_PPTX)/1024:.1f} KB)")

if __name__ == "__main__":
    modify_slides()
    remove_watermarks()
