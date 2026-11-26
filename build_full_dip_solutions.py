"""
Comprehensive Generator for DIP Long Answer Questions (Units I to V).
Creates:
1. DIP_Long_Answer_Questions_Piyush_Shahi.docx
2. DIP_Long_Answer_Questions_Nandini_Mishra.docx
"""

import os
import docx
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

def set_cell_margins(cell, top=80, bottom=80, left=120, right=120):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for margin_name, val in [('w:top', top), ('w:bottom', bottom), ('w:left', left), ('w:right', right)]:
        node = OxmlElement(margin_name)
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def add_callout(doc, text, title="ACADEMIC NOTE", fill_hex="F1F5F9", border_color_rgb=(0x1E, 0x3A, 0x8A)):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    c = tbl.cell(0, 0)
    c.width = Inches(6.5)
    set_cell_background(c, fill_hex)
    set_cell_margins(c, top=90, bottom=90, left=140, right=140)
    p = c.paragraphs[0]
    r_title = p.add_run(f"📌 {title}: ")
    r_title.bold = True
    r_title.font.size = Pt(9.5)
    r_title.font.color.rgb = RGBColor(*border_color_rgb)
    r_txt = p.add_run(text)
    r_txt.font.size = Pt(9.5)
    r_txt.font.italic = True
    doc.add_paragraph()

def add_code_block(doc, code_text):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    c = tbl.cell(0, 0)
    c.width = Inches(6.5)
    set_cell_background(c, "0F172A") # Dark Slate
    set_cell_margins(c, top=80, bottom=80, left=120, right=120)
    p = c.paragraphs[0]
    r = p.add_run(code_text)
    r.font.name = "Consolas"
    r.font.size = Pt(8.5)
    r.font.color.rgb = RGBColor(0x38, 0xBD, 0xF8) # Bright Cyan
    doc.add_paragraph()

def create_styled_table(doc, headers, data, header_bg="1E3A8A"):
    t = doc.add_table(rows=len(data) + 1, cols=len(headers))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    # Header
    for c_idx, h in enumerate(headers):
        cell = t.cell(0, c_idx)
        p = cell.paragraphs[0]
        r = p.add_run(h)
        r.bold = True
        r.font.size = Pt(9.5)
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        set_cell_background(cell, header_bg)
        set_cell_margins(cell, top=90, bottom=90, left=110, right=110)
        
    # Data rows
    for r_idx, row in enumerate(data):
        bg = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row):
            cell = t.cell(r_idx + 1, c_idx)
            p = cell.paragraphs[0]
            r = p.add_run(str(val))
            r.font.size = Pt(9.0)
            set_cell_background(cell, bg)
            set_cell_margins(cell, top=70, bottom=70, left=110, right=110)
    doc.add_paragraph()

def setup_doc_styles(doc, font_name="Calibri"):
    for s in doc.sections:
        s.top_margin = Inches(1.0)
        s.bottom_margin = Inches(1.0)
        s.left_margin = Inches(1.0)
        s.right_margin = Inches(1.0)
    
    style_normal = doc.styles['Normal']
    font = style_normal.font
    font.name = font_name
    font.size = Pt(11)
    font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
    style_normal.paragraph_format.line_spacing = 1.15
    style_normal.paragraph_format.space_after = Pt(5)

def build_student_document(filename, student_name, student_role, theme_color_hex, header_bg_hex, font_name="Calibri"):
    doc = Document()
    setup_doc_styles(doc, font_name)
    
    # ------------------ COVER BANNER ------------------
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    cell.width = Inches(6.5)
    set_cell_background(cell, theme_color_hex)
    set_cell_margins(cell, top=140, bottom=140, left=180, right=180)
    
    p0 = cell.paragraphs[0]
    p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_sub = p0.add_run("ACADEMIC EVALUATION DOSSIER • DIGITAL IMAGE PROCESSING (DIP)\n")
    r_sub.font.size = Pt(10.5)
    r_sub.font.bold = True
    r_sub.font.color.rgb = RGBColor(0x93, 0xC5, 0xFD)
    
    r_title = p0.add_run("Comprehensive Solutions to Long Answer Questions\n(Units I, II, III, IV, and V)\n\n")
    r_title.font.size = Pt(18)
    r_title.font.bold = True
    r_title.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    
    r_meta = p0.add_run(f"Candidate: {student_name} | Role: {student_role}\nDepartment of Computer Science & Engineering • Semester VII • Academic Session 2026\nLive Application: https://smart-traffic-sign-dip.streamlit.app | Codebase: https://github.com/piyushshahi01/cloudcomputing")
    r_meta.font.size = Pt(9.5)
    r_meta.font.color.rgb = RGBColor(0xE2, 0xE8, 0xF0)
    
    doc.add_paragraph()

    # =========================================================================
    # QUESTION 1 (UNIT I)
    # =========================================================================
    h1 = doc.add_heading("Q1. (Unit I – Digital Image Fundamentals)", level=1)
    h1.paragraph_format.space_before = Pt(14)
    h1.paragraph_format.space_after = Pt(4)
    
    p_q1_text = doc.add_paragraph()
    r = p_q1_text.add_run("Question Statement:\n")
    r.bold = True
    p_q1_text.add_run(
        "Explain the fundamental elements of digital image processing. Discuss image sensing and acquisition, "
        "sampling, and quantization with suitable diagrams. Also explain pixel relationships, including "
        "neighbourhood, adjacency, connectivity, and distance measures, with appropriate examples."
    )
    p_q1_text.paragraph_format.line_spacing = 1.15
    
    # 1.1 Fundamental Elements
    doc.add_heading("1.1 Fundamental Elements of Digital Image Processing (DIP)", level=2)
    p = doc.add_paragraph()
    p.add_run(
        "Digital Image Processing comprises a sequential and interconnected paradigm of algorithms designed to "
        "transform continuous sensory data into discrete matrix representations suitable for automated analysis, "
        "feature extraction, and decision making. The classical pipeline consists of ten fundamental stages:"
    )
    
    dip_elements = [
        ("1. Image Sensing & Acquisition", "Capturing continuous physical radiance and transducing it into an analog electrical signal using photo-detectors, line sensors, or CCD/CMOS matrices."),
        ("2. Image Enhancement", "Spatial-domain or transform-domain operations (histogram equalization, contrast stretching, spatial filtering) that accentuate specific features for human perception or automated tasks without adding new semantic data."),
        ("3. Image Restoration", "An objective, model-based process that attempts to invert physical degradations such as atmospheric turbulence, sensor noise, optical defocus, or motion blur using inverse and Wiener filtering."),
        ("4. Color Image Processing", "Leveraging multi-channel representations (RGB, HSV, YCbCr, CIE L*a*b*) to achieve illumination-invariant segmentation, edge detection, and pseudocolor assignment."),
        ("5. Wavelets & Multiresolution", "Decomposing imagery into distinct pyramidal frequency octaves and spatial subbands (LL, LH, HL, HH) enabling scale-invariant feature extraction and progressive transmission."),
        ("6. Image Compression", "Techniques designed to minimize coding, spatial, and psycho-visual redundancies to reduce the storage footprint and bandwidth demands (e.g., JPEG, JPEG-2000)."),
        ("7. Morphological Processing", "Mathematical set-theoretic operations (erosion, dilation, opening, closing) utilizing structuring elements to extract shape components and eliminate noise speckles."),
        ("8. Image Segmentation", "Partitioning an image into constituent disjoint, homogeneous regions or objects based on discontinuities (edges) or similarities (thresholding, region growing)."),
        ("9. Representation & Description", "Transforming segmented raw pixels into compact topological boundary descriptors (chain codes, Fourier descriptors) or regional descriptors (moments, texture, Euler number)."),
        ("10. Recognition & Interpretation", "Assigning semantic labels to detected objects based on structural rules, template matching, or classification models (e.g., recognizing 'Speed Limit 40').")
    ]
    create_styled_table(doc, ["Pipeline Element", "Technical Scope & Mathematical Objective"], dip_elements, header_bg_hex)
    
    add_code_block(doc, 
"""+----------------------------------------------------------------------------------------+
|                                  THE DIP PARADIGM                                      |
|                                                                                        |
|  [Physical Scene] ---> [Sensor Acquisition] ---> [Pre-Processing / Enhancement]        |
|                                                            |                           |
|                                                            v                           |
|  [Object Recognition] <--- [Representation] <--- [Segmentation] <--- [Restoration]     |
|           |                                                                            |
|           v                                                                            |
|   [Knowledge Base / Autonomous Decision / ADAS Navigation Action]                      |
+----------------------------------------------------------------------------------------+""")

    # 1.2 Image Sensing and Acquisition
    doc.add_heading("1.2 Image Sensing and Acquisition", level=2)
    p = doc.add_paragraph()
    p.add_run(
        "Images are generated by the combination of an illumination source and the reflection or absorption of energy "
        "by objects in the physical scene. Mathematically, an acquired image is modeled as a 2D continuous intensity function f(x, y):\n\n"
        "       f(x, y) = i(x, y) * r(x, y)\n\n"
        "where:\n"
        "• i(x, y) denotes the illumination component, bounded by: 0 < i(x, y) < ∞ (incident radiant energy flux).\n"
        "• r(x, y) denotes the reflectance component, bounded by: 0 < r(x, y) < 1 (material absorption/reflection properties).\n\n"
        "To convert this continuous energy into digital format, three principal sensor arrangements are employed:\n"
        "1. Single Sensor with Mechanical Motion: A single photo-diode measures light intensity at a single point while a 2D mechanical gantry steps horizontally and vertically. Used in high-precision micro-densitometers.\n"
        "2. Line Sensor (Linear Sensor Strip): A 1D array of sensing elements (e.g., 2048 x 1 pixels). Scanning motion in the perpendicular direction builds a 2D image. Standard in flatbed scanners, airborne remote sensing, and satellite pushbroom scanners.\n"
        "3. Sensor Array Matrix (2D Focal Plane Array): A full 2D grid of micro-sensors (CCD or CMOS) that captures the entire scene simultaneously without mechanical displacement. Standard in digital cameras, smartphones, and automotive computer vision."
    )

    # 1.3 Sampling and Quantization
    doc.add_heading("1.3 Image Sampling and Quantization", level=2)
    p = doc.add_paragraph()
    p.add_run(
        "A continuous analog image f(x, y) must be discretized in both space (spatial coordinates) and amplitude (light intensity) "
        "to be processed by digital hardware:\n\n"
        "1. Image Sampling (Spatial Discretization):\n"
        "   Sampling partitions the continuous coordinate plane into discrete regular intervals (sampling grid). The continuous "
        "   coordinates (x, y) are mapped to discrete integer indices [m, n], where m in [0, M-1] and n in [0, N-1].\n"
        "   • Nyquist-Shannon Sampling Criterion: To avoid spatial aliasing (Moiré patterns and jagged false edges), the spatial "
        "     sampling frequency fs must satisfy: fs >= 2 * fmax, where fmax is the highest spatial frequency in the analog scene.\n"
        "   • Spatial Resolution: Measured in dots-per-inch (dpi) or pixels per millimeter. Decreasing the sampling rate causes "
        "     pixelation / checkerboard blocking artifacts.\n\n"
        "2. Image Quantization (Amplitude Discretization):\n"
        "   Quantization maps the continuous range of radiant intensity f(x, y) into a finite set of L discrete integer gray levels:\n"
        "       L = 2^k\n"
        "   where k is the number of bits allocated per pixel (color depth or radiometric resolution). For standard 8-bit imaging, "
        "   k = 8, yielding L = 256 gray levels spanning [0, 255].\n"
        "   • Dynamic Range & False Contouring: If k is reduced below 6 bits (k < 6), smooth, gradual luminance transitions (such "
        "     as clear sky or skin tones) degenerate into discrete, artificial bands of constant intensity known as 'False Contouring'."
    )
    
    add_code_block(doc,
"""SAMPLING (Continuous Space -> Discrete Pixels)   QUANTIZATION (Continuous Amplitude -> Integers)
  Continuous Coordinate Plane                      Continuous Intensity Range [0.0, 1.0]
       y ^                                              ^ 1.0 ---------------- Level 255 (Pure White)
         |  . . . . .                                   |     ================ Level 192
         |  . x x x .  Discrete Matrix Grid             |     ================ Level 128 (Mid-Gray)
         |  . x p x .  f[m, n] of size M x N            |     ================ Level 64
         +------------> x                               +---- 0.0 ------------ Level 0   (Pure Black)
                                                              Discrete quantization steps (k = 8 bits)""")

    # 1.4 Pixel Relationships
    doc.add_heading("1.4 Pixel Relationships: Neighbourhoods, Adjacency, Connectivity & Distance", level=2)
    p = doc.add_paragraph()
    p.add_run(
        "To analyze object structures, topology, and boundaries, rigorous spatial mathematical relationships between "
        "pixels must be defined for a reference pixel p at coordinate (x, y):\n\n"
        "A. Pixel Neighbourhoods:\n"
        "1. 4-Neighbours of p, denoted N4(p):\n"
        "   Consists of the four orthogonal horizontal and vertical neighbours of p:\n"
        "       N4(p) = {(x+1, y), (x-1, y), (x, y+1), (x, y-1)}\n"
        "   Each 4-neighbour is at a unit distance (distance = 1) from p.\n\n"
        "2. Diagonal Neighbours of p, denoted ND(p):\n"
        "   Consists of the four corner neighbours of p:\n"
        "       ND(p) = {(x+1, y+1), (x+1, y-1), (x-1, y+1), (x-1, y-1)}\n"
        "   Each diagonal neighbour is at a Euclidean distance of sqrt(2) from p.\n\n"
        "3. 8-Neighbours of p, denoted N8(p):\n"
        "   The union of the 4-neighbours and the diagonal neighbours:\n"
        "       N8(p) = N4(p) U ND(p)\n\n"
        "B. Pixel Adjacency:\n"
        "Adjacency requires both spatial proximity and intensity similarity. Let V denote the subset of allowable gray levels "
        "defining similarity (e.g., in binary images, V = {1}):\n"
        "• 4-Adjacency: Two pixels p and q with values from V are 4-adjacent if q is in N4(p).\n"
        "• 8-Adjacency: Two pixels p and q with values from V are 8-adjacent if q is in N8(p).\n"
        "• Mixed Adjacency (m-Adjacency): Two pixels p and q with values from V are m-adjacent if:\n"
        "     1. q is in N4(p), OR\n"
        "     2. q is in ND(p) AND the intersection N4(p) ∩ N4(q) contains NO pixels whose values are in V.\n"
        "Significance of m-Adjacency: Eliminates the ambiguous multiple pathways frequently encountered in 8-adjacency.\n\n"
        "Path Ambiguity Proof:\n"
        "Consider the 3 x 3 binary matrix where V = {1}:\n"
        "       0   1(q)  1\n"
        "       0   1     0\n"
        "       1(p) 0    0\n"
        "Under 8-adjacency, there are multiple redundant paths between p and q (including closed circular loops). "
        "Under m-adjacency, the intersection N4(p) ∩ N4(q) contains a pixel with value 1, which strictly forbids the direct "
        "diagonal jump between diagonal neighbours, establishing a single unique non-ambiguous path.\n\n"
        "C. Distance Measures:\n"
        "For a distance function D to be a valid mathematical metric over pixels p(x, y), q(s, t), and z(u, v), it must satisfy:\n"
        "1. Non-negativity: D(p, q) >= 0; D(p, q) = 0 if and only if p = q.\n"
        "2. Symmetry: D(p, q) = D(q, p).\n"
        "3. Triangle Inequality: D(p, z) <= D(p, q) + D(q, z).\n\n"
        "The three primary distance metrics in Digital Image Processing are:"
    )
    
    dist_metrics = [
        ("Euclidean Distance (De)", "De(p, q) = sqrt((x - s)^2 + (y - t)^2)", "Measures straight-line physical geometric distance. Points at equal Euclidean distance form concentric circles centered at p."),
        ("City-Block Distance (D4)", "D4(p, q) = |x - s| + |y - t|", "Corresponds to the shortest 4-connected path length (horizontal and vertical steps only). Equal distance loci form diamond shapes."),
        ("Chessboard Distance (D8)", "D8(p, q) = max(|x - s|, |y - t|)", "Corresponds to the minimum 8-connected path length (king's move in chess). Equal distance loci form squares centered at p.")
    ]
    create_styled_table(doc, ["Metric Name", "Mathematical Formulation", "Topological Geometric Interpretation"], dist_metrics, header_bg_hex)
    
    p_ex = doc.add_paragraph()
    p_ex.add_run(
        "Worked Numerical Distance Example:\n"
        "Let pixel p be located at coordinates (2, 1) and pixel q be located at coordinates (5, 5):\n"
        "• Euclidean Distance:   De(p, q) = sqrt((2 - 5)^2 + (1 - 5)^2) = sqrt((-3)^2 + (-4)^2) = sqrt(9 + 16) = sqrt(25) = 5.00 units.\n"
        "• City-Block Distance:  D4(p, q) = |2 - 5| + |1 - 5| = |-3| + |-4| = 3 + 4 = 7.00 units.\n"
        "• Chessboard Distance:  D8(p, q) = max(|2 - 5|, |1 - 5|) = max(3, 4) = 4.00 units."
    )
    add_callout(doc, "Notice that D8 <= De <= D4 for any pair of coordinates in a digital grid. D8 matches the minimum steps required when diagonal moves are permitted at unit cost.", "METRIC HIERARCHY")

    # =========================================================================
    # QUESTION 2 (UNIT II)
    # =========================================================================
    h2 = doc.add_heading("Q2. (Unit II – Image Enhancement & Color Image Processing)", level=1)
    h2.paragraph_format.space_before = Pt(14)
    h2.paragraph_format.space_after = Pt(4)
    
    p_q2_text = doc.add_paragraph()
    r = p_q2_text.add_run("Question Statement:\n")
    r.bold = True
    p_q2_text.add_run(
        "Explain histogram equalization and its role in image enhancement. Discuss spatial-domain smoothing "
        "and sharpening filters with suitable examples. Additionally, explain RGB, YUV, and HSI colour models "
        "and their applications in colour image processing."
    )
    
    # 2.1 Histogram Equalization
    doc.add_heading("2.1 Histogram Equalization and Its Role in Enhancement", level=2)
    p = doc.add_paragraph()
    p.add_run(
        "The histogram of a digital image with gray levels in the range [0, L-1] is a discrete function h(rk) = nk, "
        "where rk is the k-th gray level and nk is the number of pixels in the image possessing gray level rk.\n\n"
        "Normalized Histogram (Probability Density Function):\n"
        "       pr(rk) = nk / (M * N),   for k = 0, 1, 2, ..., L-1\n"
        "where M * N is the total pixel count. pr(rk) represents an empirical estimate of the probability of occurrence of intensity rk.\n\n"
        "Mathematical Derivation (Continuous Formulation):\n"
        "Let r denote the continuous input gray level normalized to [0, 1]. We seek a transformation function s = T(r) satisfying:\n"
        "1. T(r) is strictly monotonically increasing for 0 <= r <= 1 (prevents gray-level reversals).\n"
        "2. 0 <= T(r) <= 1 for 0 <= r <= 1 (preserves dynamic range boundaries).\n\n"
        "From probability theory, the probability density of the transformed variable s is given by:\n"
        "       ps(s) = pr(r) * |dr / ds|\n"
        "To obtain an equalized uniform probability density function ps(s) = 1 across [0, 1], we set:\n"
        "       ds = pr(r) dr   ===>   s = T(r) = Integral from 0 to r of pr(w) dw\n"
        "Thus, the continuous transformation function is the Cumulative Distribution Function (CDF) of r.\n\n"
        "Discrete Formulation (Digital Images):\n"
        "For an image with L discrete levels, the transformation is expressed as:\n"
        "       sk = T(rk) = round[ (L - 1) * Sum(j=0 to k) pr(rj) ] = round[ (L - 1) / (M * N) * Sum(j=0 to k) nj ]\n\n"
        "Role in Image Enhancement:\n"
        "Real-world images captured under washed-out, dark, or overcast conditions exhibit histograms clustered in narrow bands. "
        "Histogram equalization dynamically stretches and redistributes these crowded gray levels across the entire dynamic range [0, L-1]. "
        "This linearizes the cumulative probability function, maximizes visual contrast, and maximizes image information entropy."
    )
    
    # Numerical Example
    p_num = doc.add_paragraph()
    p_num.add_run("Worked Step-by-Step Numerical Example (L = 8, Image 64 x 64, MN = 4096):\n").bold = True
    
    hist_example_data = [
        ("r0 = 0", "790", "0.1929", "0.1929", "7 * 0.1929 = 1.35", "s0 = 1", "790"),
        ("r1 = 1", "1023", "0.2498", "0.4427", "7 * 0.4427 = 3.10", "s1 = 3", "1023"),
        ("r2 = 2", "850", "0.2075", "0.6502", "7 * 0.6502 = 4.55", "s2 = 5", "850"),
        ("r3 = 3", "656", "0.1602", "0.8104", "7 * 0.8104 = 5.67", "s3 = 6", "656"),
        ("r4 = 4", "329", "0.0803", "0.8907", "7 * 0.8907 = 6.23", "s4 = 6", "656 + 329 = 985"),
        ("r5 = 5", "245", "0.0598", "0.9505", "7 * 0.9505 = 6.65", "s5 = 7", "245"),
        ("r6 = 6", "122", "0.0298", "0.9803", "7 * 0.9803 = 6.86", "s6 = 7", "245 + 122 = 367"),
        ("r7 = 7", "81", "0.0197", "1.0000", "7 * 1.0000 = 7.00", "s7 = 7", "367 + 81 = 448")
    ]
    create_styled_table(doc, ["Gray Level (rk)", "Pixel Count (nk)", "PDF pr(rk)", "CDF", "Raw Mapping", "Equalized Level (sk)", "Final Merged nk"], hist_example_data, header_bg_hex)

    # 2.2 Spatial-Domain Smoothing Filters
    doc.add_heading("2.2 Spatial-Domain Smoothing Filters", level=2)
    p = doc.add_paragraph()
    p.add_run(
        "Spatial filtering modifies pixel values directly via spatial convolution with a sub-image kernel (mask) of size m x n "
        "(typically odd, e.g., 3 x 3 or 5 x 5). Smoothing (low-pass) filters attenuate high-frequency components (noise, fine edges) "
        "to achieve noise reduction and background blurring:\n\n"
        "1. Linear Smoothing Filters:\n"
        "• Box Averaging Filter: Replaces the center pixel with the arithmetic mean of its neighbourhood. A 3 x 3 standard box kernel is:\n"
        "       w = (1/9) * [ 1  1  1 ;\n"
        "                     1  1  1 ;\n"
        "                     1  1  1 ]\n"
        "  Limitation: Indiscriminately blurs sharp edges, creating unnatural fuzziness.\n\n"
        "• Weighted Gaussian Filter: Weights decay exponentially with radial distance from the center, modeling an isotropic Gaussian bell curve:\n"
        "       G(x, y) = (1 / (2 * pi * sigma^2)) * exp( - (x^2 + y^2) / (2 * sigma^2) )\n"
        "  A standard 3 x 3 discrete Gaussian approximation is:\n"
        "       w = (1/16) * [ 1  2  1 ;\n"
        "                      2  4  2 ;\n"
        "                      1  2  1 ]\n"
        "  Advantage: Circularly symmetric, suppresses noise while preserving significantly more edge fidelity than simple box averaging.\n\n"
        "2. Non-Linear Order-Statistic Filters (Median Filter):\n"
        "The median filter sorts all pixel intensities in the filter window and replaces the center pixel with the median value:\n"
        "       g(x, y) = median{ f(s, t) | (s, t) in Sxy }\n"
        "Crucial Advantage: Outstanding capability to purge impulse noise (salt-and-pepper noise) with ZERO blurring of high-contrast step edges."
    )

    # 2.3 Spatial-Domain Sharpening Filters
    doc.add_heading("2.3 Spatial-Domain Sharpening Filters", level=2)
    p = doc.add_paragraph()
    p.add_run(
        "Sharpening aims to accentuate intensity transitions (edges, boundaries, fine textures) and recover lost details. "
        "Because smoothing is equivalent to integration, sharpening is fundamentally achieved through spatial differentiation:\n\n"
        "1. First-Order Derivative (Gradient):\n"
        "The spatial gradient of f(x, y) is defined as the vector:\n"
        "       grad(f) = [ Gx ; Gy ] = [ df/dx ; df/dy ]\n"
        "Magnitude: M(x, y) = sqrt(Gx^2 + Gy^2) ~= |Gx| + |Gy|\n"
        "Direction: alpha(x, y) = arctan(Gy / Gx)\n"
        "Sobel Operators apply 3 x 3 kernels with central directional weighting:\n"
        "       Gx = [ -1  0  +1 ;        Gy = [ -1  -2  -1 ;\n"
        "              -2  0  +2 ;                0   0   0 ;\n"
        "              -1  0  +1 ]               +1  +2  +1 ]\n"
        "Sobel derivatives produce thick responses along ramps and step edges.\n\n"
        "2. Second-Order Derivative (The Laplacian):\n"
        "The Laplacian is an isotropic (rotation-invariant) linear operator defined as:\n"
        "       Del^2 f = d^2 f / dx^2 + d^2 f / dy^2\n"
        "In discrete spatial coordinates:\n"
        "       Del^2 f = [f(x+1, y) + f(x-1, y) + f(x, y+1) + f(x, y-1)] - 4 * f(x, y)\n"
        "Kernels (4-neighbour and 8-neighbour diagonal extension):\n"
        "       w4 = [  0   1   0 ;       w8 = [  1   1   1 ;\n"
        "               1  -4   1 ;               1  -8   1 ;\n"
        "               0   1   0 ]               1   1   1 ]\n\n"
        "Laplacian Image Sharpening Formulation:\n"
        "To sharpen an image, we subtract the negative-centered Laplacian from the original image:\n"
        "       g(x, y) = f(x, y) - Del^2 f(x, y)    (if center coefficient is negative)\n"
        "       g(x, y) = f(x, y) + Del^2 f(x, y)    (if center coefficient is positive)\n\n"
        "3. Unsharp Masking and High-Boost Filtering:\n"
        "A classical graphic arts technique implemented digitally:\n"
        "Step 1: Blur the original image: f_bar(x, y)\n"
        "Step 2: Generate the unsharp mask: g_mask(x, y) = f(x, y) - f_bar(x, y)\n"
        "Step 3: Add the weighted mask back: g(x, y) = f(x, y) + k * g_mask(x, y)\n"
        "• When k = 1: Standard unsharp masking.\n"
        "• When k > 1: High-boost filtering (boosts high frequencies while retaining base image amplitude)."
    )

    # 2.4 Color Models and Applications
    doc.add_heading("2.4 Color Models and Their Applications in Image Processing", level=2)
    p = doc.add_paragraph()
    p.add_run(
        "A color model is an abstract mathematical framework specifying how colors can be represented as tuples of numbers "
        "(typically 3 or 4 channels). Different applications require specialized color spaces:"
    )
    
    color_models_data = [
        ("RGB (Red, Green, Blue)", "3D Cartesian additive coordinate cube. Primary spectral wavelengths: R=700nm, G=546nm, B=435nm.", "Hardware acquisition and display (CCD/CMOS sensors, LCD, OLED screens). Highly unsuited for segmentation due to extreme channel correlation under illumination changes."),
        ("YUV / YCbCr", "Decouples Luminance (Y) from Chrominance (U/V or Cb/Cr). Y = 0.299R + 0.587G + 0.114B.", "Television broadcast (NTSC, PAL) and image/video compression (JPEG, MPEG, H.264). Exploits human eye's lower spatial acuity for color by subsampling chroma (4:2:0 format) saving 50% bandwidth."),
        ("HSI / HSV (Hue, Saturation, Intensity/Value)", "Cylindrical polar coordinate system. Decouples chromatic identity (H: dominant wavelength [0-360 deg]) and purity (S: [0-1]) from brightness (I/V: [0-1]).", "Color segmentation, object detection, autonomous driving traffic sign tracking, skin tone analysis. Enables contrast enhancement on the I channel without distorting underlying color hues.")
    ]
    create_styled_table(doc, ["Color Model", "Mathematical Foundation & Representation", "Practical DIP Applications & Benefits"], color_models_data, header_bg_hex)

    # =========================================================================
    # QUESTION 3 (UNIT III)
    # =========================================================================
    h3 = doc.add_heading("Q3. (Unit III – Image Segmentation and Wavelets)", level=1)
    h3.paragraph_format.space_before = Pt(14)
    h3.paragraph_format.space_after = Pt(4)
    
    p_q3_text = doc.add_paragraph()
    r = p_q3_text.add_run("Question Statement:\n")
    r.bold = True
    p_q3_text.add_run(
        "What is image segmentation? Explain global and adaptive thresholding techniques, edge detection, "
        "edge linking, and boundary detection. Discuss how region-based segmentation can be used to identify "
        "objects in a complex image."
    )
    
    # 3.1 Definition of Segmentation
    doc.add_heading("3.1 Formal Mathematical Definition of Image Segmentation", level=2)
    p = doc.add_paragraph()
    p.add_run(
        "Image segmentation is the foundational process of partitioning a digital image R into n distinct, constituent, "
        "non-overlapping subregions R1, R2, ..., Rn such that:\n"
        "1. Completeness: Union of all regions equals the entire image plane:  U(i=1 to n) Ri = R.\n"
        "2. Connectedness: Each region Ri is a connected set of pixels.\n"
        "3. Disjointness: Regions are mutually exclusive:  Ri ∩ Rj = ∅, for all i != j.\n"
        "4. Homogeneity Predicate: Pixels in the same region share a uniform property:  P(Ri) = TRUE for each i.\n"
        "5. Distinctness: Adjacent regions exhibit distinct characteristics:  P(Ri U Rj) = FALSE for any adjacent regions Ri and Rj."
    )

    # 3.2 Thresholding Techniques
    doc.add_heading("3.2 Global, Otsu's, and Adaptive Thresholding Techniques", level=2)
    p = doc.add_paragraph()
    p.add_run(
        "Thresholding converts a grayscale image f(x, y) into a binary mask g(x, y) based on intensity partitioning:\n\n"
        "1. Global Thresholding:\n"
        "A single constant threshold T is applied across the entire image:\n"
        "       g(x, y) = 1  if f(x, y) > T ;   0  otherwise\n"
        "• Basic Global Iterative Algorithm:\n"
        "  Step 1: Choose an initial estimate T (e.g., the average intensity of the image).\n"
        "  Step 2: Segment the image into two pixel groups: G1 (pixels with f > T) and G2 (pixels with f <= T).\n"
        "  Step 3: Compute the mean intensities m1 and m2 of groups G1 and G2.\n"
        "  Step 4: Update threshold: T_new = 0.5 * (m1 + m2).\n"
        "  Step 5: Repeat steps 2-4 until |T - T_new| < Delta_T (convergence tolerance).\n\n"
        "2. Otsu's Optimal Thresholding Algorithm (Maximum Inter-Class Variance):\n"
        "Otsu's method calculates the optimal threshold k* that maximizes the between-class variance sigma_B^2(k), "
        "which is equivalent to minimizing the within-class variance:\n"
        "       sigma_B^2(k) = omega0(k) * [mu0(k) - muT]^2 + omega1(k) * [mu1(k) - muT]^2\n"
        "where omega0(k) and omega1(k) are the class probabilities, mu0(k) and mu1(k) are the class mean intensities, "
        "and muT is the global mean intensity of the entire image.\n"
        "Advantage: Completely non-parametric, unsupervised, and mathematically optimal for bimodal histograms.\n\n"
        "3. Adaptive / Local Thresholding:\n"
        "In scenes featuring uneven illumination, strong shadows, or vignetting, a single global cutoff fails completely. "
        "Adaptive thresholding dynamically calculates a unique threshold T(x, y) for every pixel coordinate based on statistical "
        "measures computed over an n x n local spatial window (e.g., local mean mu_local or local standard deviation sigma_local):\n"
        "       T(x, y) = mu_local(x, y) - C   (Mean thresholding with offset C)\n"
        "       T(x, y) = m(x, y) * [ 1 + k * (s(x, y) / R - 1) ]   (Sauvola's document thresholding)"
    )

    # 3.3 Edge Detection, Linking & Boundary Detection
    doc.add_heading("3.3 Edge Detection, Edge Linking, and Boundary Detection", level=2)
    p = doc.add_paragraph()
    p.add_run(
        "A. Edge Detection Operators:\n"
        "Edges represent local spatial discontinuities in intensity. They are detected using derivative operators:\n"
        "• Sobel and Prewitt: Compute spatial gradients Gx and Gy via 3 x 3 discrete convolution.\n"
        "• Laplacian of Gaussian (LoG / Marr-Hildreth): Smooths with a Gaussian, computes second derivatives, and detects "
        "  boundaries at zero-crossings.\n"
        "• Canny's Optimal Edge Detector: The industry benchmark adhering to three performance criteria (low error rate, "
        "  single response to an edge, and localization precision). Executes in 4 sequential stages:\n"
        "     1. 2D Gaussian smoothing to suppress noise.\n"
        "     2. Directional gradient magnitude and orientation calculation.\n"
        "     3. Non-Maximum Suppression (NMS) to thin thick gradient ridges into single-pixel edges.\n"
        "     4. Hysteresis Dual-Thresholding using T_high and T_low to link strong edges and eliminate spurious noise.\n\n"
        "B. Edge Linking Techniques:\n"
        "Raw edge points are frequently fragmented due to noise and non-uniform lighting. Edge linking bridges these gaps:\n"
        "1. Local Processing: Two edge pixels p and q are linked if both their gradient magnitude difference and angular orientation "
        "   difference fall within specified tolerances: |M(p) - M(q)| <= E  and  |alpha(p) - alpha(q)| <= A.\n"
        "2. Global Processing via the Hough Transform: Used to detect geometric curves (lines, circles) across scattered points. "
        "   Maps Cartesian collinear points (x, y) into sinusoidal curves intersecting in parametric space (rho, theta):\n"
        "       rho = x * cos(theta) + y * sin(theta)\n"
        "   Accumulator array cells identify peaks corresponding to prominent linear boundaries regardless of fragmentation.\n\n"
        "C. Boundary Detection: Employs graph-theoretic heuristic search algorithms (A* search, dynamic programming) to find optimal "
        "minimum-cost edge paths connecting boundary segments based on edge strength and curvature continuity."
    )

    # 3.4 Region-Based Segmentation
    doc.add_heading("3.4 Region-Based Segmentation for Complex Images", level=2)
    p = doc.add_paragraph()
    p.add_run(
        "While edge-based methods frequently fail in noisy or heavily textured scenes because edge fragments cannot be closed, "
        "region-based segmentation operates directly on regional area homogeneity:\n\n"
        "1. Region Growing:\n"
        "Starts with an initial set of 'seed pixels' and appends adjacent neighbouring pixels that satisfy predefined similarity criteria:\n"
        "• Seed Selection: Based on local intensity extremes, color clusters, or manual user input.\n"
        "• Similarity Predicate: |f(x, y) - z_mean| <= T_similarity.\n"
        "• Stopping Rule: The region stops growing when no adjacent 4- or 8-connected candidate pixels qualify.\n\n"
        "2. Region Splitting and Merging (Quadtree Decomposition):\n"
        "Operates hierarchically by subdividing an image into smaller and smaller quadrants until every quadrant satisfies "
        "homogeneity predicate P(Ri) = TRUE:\n"
        "• Step 1 (Split): If P(Ri) = FALSE for any region, recursively split it into 4 disjoint quadrants (R1, R2, R3, R4).\n"
        "• Step 2 (Merge): Merge adjacent regions Rj and Rk if their union satisfies homogeneity: P(Rj U Rk) = TRUE.\n"
        "• Step 3 (Stop): Terminate when no further splits or merges are mathematically permissible."
    )
    add_code_block(doc,
"""QUADTREE DECOMPOSITION FOR REGION SPLITTING & MERGING:
+-------------------+           R0 (Full Image)
|        |    R1    |          /   |    |    \
|   R0   |----------|  ===>   R0  R1   R2    R3
|        | R2  | R3 |               / \  / \
+-------------------+              ...   ...
1. Split any region where intensity variance is high: Var(R) > T_var
2. Merge adjacent blocks if their mean intensity difference is small: |mu_A - mu_B| < T_merge""")

    # =========================================================================
    # QUESTION 4 (UNIT IV)
    # =========================================================================
    h4 = doc.add_heading("Q4. (Unit IV – Image Compression)", level=1)
    h4.paragraph_format.space_before = Pt(14)
    h4.paragraph_format.space_after = Pt(4)
    
    p_q4_text = doc.add_paragraph()
    r = p_q4_text.add_run("Question Statement:\n")
    r.bold = True
    p_q4_text.add_run(
        "Explain the need for image compression and discuss inter-pixel redundancy and psycho-visual redundancy. "
        "Differentiate between lossless and lossy compression techniques. Explain the working of the "
        "Discrete Cosine Transform (DCT) and discuss the JPEG and JPEG-2000 compression standards."
    )
    
    # 4.1 Need for Compression & Redundancies
    doc.add_heading("4.1 The Need for Image Compression and Data Redundancies", level=2)
    p = doc.add_paragraph()
    p.add_run(
        "Digital images demand enormous data storage and communication bandwidth. For instance, a single uncompressed "
        "1080p Full HD video stream (1920 x 1080 pixels, 24-bit color, 60 fps) generates:\n"
        "       Bandwidth = 1920 * 1080 * 3 bytes * 60 fps ~= 373.24 MB/s ~= 2.98 Gbps\n"
        "Without aggressive data compression, broadband internet, satellite communication, and cloud storage would be completely infeasible.\n\n"
        "Compression Ratio (C) and Relative Redundancy (Rd):\n"
        "       C = b / b_prime ;       Rd = 1 - (1 / C)\n"
        "where b is the number of bits in the uncompressed representation and b_prime is the compressed representation.\n\n"
        "The Three Fundamental Redundancies Targeted in DIP:\n"
        "1. Inter-Pixel (Spatial) Redundancy:\n"
        "   Neighboring pixels in an image are highly correlated due to physical object continuity. Adjacent pixels along a scanline "
        "   frequently possess nearly identical gray levels. This redundancy is removed by Run-Length Encoding (RLE) or Predictive "
        "   Coding (Differential Pulse Code Modulation - DPCM).\n\n"
        "2. Coding Redundancy:\n"
        "   Occurs when variable gray levels are represented using fixed-length codewords (e.g., standard 8-bit bytes for all 256 levels). "
        "   By assigning shorter codewords to frequently occurring intensities and longer codewords to rare intensities (Variable Length "
        "   Coding - Huffman or Arithmetic coding), the average code length approaches the theoretical Shannon entropy boundary.\n\n"
        "3. Psycho-Visual Redundancy:\n"
        "   The Human Visual System (HVS) does not respond equally to all visual frequencies. The human eye has low sensitivity to fine "
        "   high-frequency spatial details and subtle chrominance fluctuations compared to luminance contrast. Removing this imperceptible "
        "   information via Quantization drastically reduces data volume irreversibly (Lossy Compression)."
    )

    # 4.2 Lossless vs Lossy
    doc.add_heading("4.2 Lossless vs. Lossy Compression Techniques", level=2)
    lossless_vs_lossy = [
        ("Feature / Metric", "Lossless Compression", "Lossy Compression"),
        ("Reconstruction Integrity", "Exact mathematical reproduction: f(x, y) = f_hat(x, y). Zero error.", "Approximation: f(x, y) ~= f_hat(x, y). Irreversible loss of fine details."),
        ("Compression Ratio", "Low: Typically 1.5:1 to 3:1.", "High: From 10:1 to 100:1+."),
        ("Distortion & Artifacts", "Zero distortion. Mean Squared Error (MSE) = 0, PSNR = Infinity.", "Quantization noise, blocking artifacts (JPEG), ringing artifacts."),
        ("Techniques & Algorithms", "Huffman coding, Arithmetic coding, LZW, Run-Length Encoding (RLE).", "Transform coding (DCT, DWT), Vector Quantization, JPEG, MPEG, H.264."),
        ("Standard File Formats", "PNG, GIF, TIFF, RAW, Medical DICOM.", "JPEG, WebP, MP4, AVIF."),
        ("Application Domains", "Medical diagnosis (X-Ray/MRI), legal archives, military satellite imagery.", "Consumer photography, web video streaming, commercial broadcasting.")
    ]
    create_styled_table(doc, lossless_vs_lossy[0], lossless_vs_lossy[1:], header_bg_hex)

    # 4.3 Discrete Cosine Transform (DCT)
    doc.add_heading("4.3 Discrete Cosine Transform (DCT) and Energy Compaction", level=2)
    p = doc.add_paragraph()
    p.add_run(
        "The 2D Discrete Cosine Transform (2D-DCT) maps spatial pixel blocks into the spatial frequency domain. "
        "For an N x N image block f(x, y), the forward 2D-DCT is defined as:\n\n"
        "       F(u, v) = (2/N) * C(u) * C(v) * Sum(x=0 to N-1) Sum(y=0 to N-1) f(x, y) * cos[((2x+1)u*pi)/(2N)] * cos[((2y+1)v*pi)/(2N)]\n\n"
        "where C(u) = 1/sqrt(2) for u = 0, and C(u) = 1 for u > 0 (similarly for C(v)).\n\n"
        "Why DCT is Superior to the Discrete Fourier Transform (DFT) for Images:\n"
        "1. Real-Valued Arithmetic: DCT uses real cosine basis functions, eliminating imaginary complex numbers.\n"
        "2. Energy Compaction Property: The DCT packs the vast majority of visual information energy into a tiny cluster of "
        "   low-frequency coefficients in the top-left corner of the transform matrix (DC coefficient F(0,0) and low-order AC coefficients).\n"
        "3. Boundary Discontinuity Elimination: The DFT implicitly assumes periodic repetition of the block, creating severe artificial step "
        "   discontinuities at block borders which produce high-frequency ringing. In contrast, DCT implicitly performs even-symmetric "
        "   mirror reflection across boundaries, ensuring smooth continuity and zero edge jumps."
    )

    # 4.4 JPEG vs JPEG-2000
    doc.add_heading("4.4 JPEG and JPEG-2000 Compression Standards", level=2)
    p = doc.add_paragraph()
    p.add_run(
        "A. Baseline JPEG Architecture (DCT-Based):\n"
        "1. Color Space Conversion: RGB is converted to YCbCr to separate luminance from chrominance.\n"
        "2. Chroma Subsampling: Cb and Cr are subsampled at 4:2:0 (halving horizontal and vertical resolution).\n"
        "3. Block Partitioning: The image is split into non-overlapping 8 x 8 pixel blocks.\n"
        "4. 2D-DCT Computation: Applied to each 8 x 8 block, producing 1 DC coefficient and 63 AC coefficients.\n"
        "5. Quantization: Each coefficient is divided by a psycho-visual quantization matrix Q(u, v) and rounded:\n"
        "       F_quant(u, v) = round[ F(u, v) / Q(u, v) ]   <--- (The sole lossy step in JPEG)\n"
        "6. Zig-Zag Scanning: Reorders the 63 AC coefficients in ascending frequency order, clustering long sequences of trailing zeros.\n"
        "7. Entropy Coding: DC coefficients are encoded via Differential Pulse Code Modulation (DPCM); AC coefficients are encoded via "
        "   Run-Length Encoding (RLE) followed by Huffman coding.\n"
        "• Primary Drawback: At low bitrates (< 0.5 bpp), independent 8 x 8 block processing causes severe, objectionable 'blocking artifacts'.\n\n"
        "B. JPEG-2000 Architecture (Wavelet-Based DWT):\n"
        "1. Discrete Wavelet Transform (DWT): Employs Daubechies 9/7 biorthogonal wavelets (lossy) or Le Gall 5/3 wavelets (lossless) "
        "   applied to the ENTIRE image continuously (no 8 x 8 blocking).\n"
        "2. Multi-Resolution Subband Decomposition: Decomposes the image into octave subbands (LL, LH, HL, HH).\n"
        "3. EBCOT (Embedded Block Coding with Optimal Truncation): Performs sophisticated bit-plane entropy coding.\n"
        "4. Superior Features of JPEG-2000:\n"
        "   • Zero blocking artifacts: Degrades gracefully into smooth blur rather than sharp grid tiles.\n"
        "   • Region of Interest (ROI) Coding: Allocates higher fidelity to vital objects (e.g., face or tumor) and high compression to background.\n"
        "   • Progressive Transmission: Allows streaming by progressive resolution, quality, or color components.\n"
        "   • Unified Architecture: The exact same pipeline supports both lossless and lossy compression."
    )

    # =========================================================================
    # QUESTION 5 (UNIT V)
    # =========================================================================
    h5 = doc.add_heading("Q5. (Unit V – Video Coding and Segmentation)", level=1)
    h5.paragraph_format.space_before = Pt(14)
    h5.paragraph_format.space_after = Pt(4)
    
    p_q5_text = doc.add_paragraph()
    r = p_q5_text.add_run("Question Statement:\n")
    r.bold = True
    p_q5_text.add_run(
        "Explain the fundamentals of video coding. Discuss I-frames, P-frames, and B-frames, inter-frame redundancy, "
        "and motion estimation techniques. Also explain the role of video segmentation, object detection, and "
        "tracking in video processing applications."
    )
    
    # 5.1 Fundamentals of Video Coding
    doc.add_heading("5.1 Fundamentals of Video Coding: Spatial vs. Temporal Redundancy", level=2)
    p = doc.add_paragraph()
    p.add_run(
        "A digital video sequence is a 3D spatiotemporal signal I(x, y, t), where x and y represent spatial coordinates and t denotes time. "
        "Standard video captures 24 to 60 frames per second. Video coding exploits two distinct redundancies to achieve high compression ratios (up to 200:1):\n"
        "1. Intra-Frame (Spatial) Redundancy: Redundancy among pixels within the same static frame (identical to image compression).\n"
        "2. Inter-Frame (Temporal) Redundancy: High statistical correlation between consecutive video frames separated by only 16 to 33 milliseconds. "
        "   In typical video sequences, the background remains stationary while objects move smoothly. Transmitting the full frame repeatedly is "
        "   massively redundant; modern encoders transmit only the residual difference and motion vectors."
    )

    # 5.2 Picture Types & GOP
    doc.add_heading("5.2 Picture Types: I-Frames, P-Frames, B-Frames, and the GOP Structure", level=2)
    p = doc.add_paragraph()
    p.add_run(
        "Modern video compression standards (MPEG-2, MPEG-4, H.264/AVC, H.265/HEVC) categorize video frames into three distinct types:"
    )
    
    frame_types_data = [
        ("I-Frame (Intra-Coded)", "Self-contained; encoded independently of all other frames using spatial DCT/DWT compression alone.", "Lowest compression (~10:1 to 15:1).", "Acts as random access points (seeking/channel change) and error recovery anchors. Prevents temporal error propagation."),
        ("P-Frame (Predicted)", "Inter-coded using unidirectional forward motion-compensated prediction from the preceding I or P anchor frame.", "Moderate to high compression (~20:1 to 40:1).", "Encodes only motion vectors and the residual prediction error matrix. Exploits temporal forward correlation."),
        ("B-Frame (Bi-directionally Predicted)", "Interpolated using bidirectional motion compensation from BOTH a past reference frame and a future reference frame.", "Highest compression (~50:1 to 100:1+).", "Provides maximum bitrate reduction. Requires frame reordering in the encoder buffer (decode order differs from display order).")
    ]
    create_styled_table(doc, ["Frame Type", "Coding Principle & Dependency", "Compression Efficiency", "Operational Function in Video Streams"], frame_types_data, header_bg_hex)
    
    add_code_block(doc,
"""GROUP OF PICTURES (GOP) STRUCTURE:
Display Order:   I1 ---> B2 ---> B3 ---> P4 ---> B5 ---> B6 ---> P7 ---> I8
                  |        ^      ^       |
                  +--------+------+-------+ (B2 & B3 predicted from I1 and P4)
Decode Order:    I1 ===> P4 ===> B2 ===> B3 ===> P7 ===> B5 ===> B6 ===> I8""")

    # 5.3 Motion Estimation & Compensation
    doc.add_heading("5.3 Inter-Frame Redundancy and Motion Estimation Techniques", level=2)
    p = doc.add_paragraph()
    p.add_run(
        "Motion Estimation (ME) and Motion Compensation (MC) constitute the computational core of video encoders:\n\n"
        "1. Block Matching Algorithm (BMA):\n"
        "The current frame is divided into non-overlapping macroblocks (typically 16 x 16 pixels). For each current block B(x, y), "
        "the encoder searches a defined search window [-p, +p] in the reference frame to locate the best-matching candidate block B(x+u, y+v). "
        "The displacement (u, v) is the Motion Vector (MV).\n\n"
        "2. Matching Criteria / Cost Functions:\n"
        "• Sum of Absolute Differences (SAD):\n"
        "       SAD(u, v) = Sum(i=0 to N-1) Sum(j=0 to N-1) | I_current(x+i, y+j) - I_ref(x+i+u, y+j+v) |\n"
        "  SAD is preferred in hardware implementations because it avoids expensive multiplication operations.\n"
        "• Mean Squared Error (MSE):\n"
        "       MSE(u, v) = (1 / N^2) * Sum(i=0 to N-1) Sum(j=0 to N-1) [ I_current(x+i, y+j) - I_ref(x+i+u, y+j+v) ]^2\n\n"
        "3. Search Strategies:\n"
        "• Exhaustive (Full) Search: Tests every integer pixel position in the search window. Guarantees global minimum SAD but is computationally prohibitive (up to 70% of encoder CPU time).\n"
        "• Three-Step Search (TSS): Evaluates 9 candidate points at a large step size (e.g., +/- 4 pixels), picks the point of minimum SAD, halves the step size, and repeats. Reaches convergence in only 25 search steps vs 225 steps for full search.\n"
        "• Diamond Search (DS): Uses diamond-shaped search patterns (Large Diamond LDSP and Small Diamond SDSP). Standard in real-time H.264/HEVC encoders."
    )

    # 5.4 Video Segmentation
    doc.add_heading("5.4 Video Segmentation: Background Subtraction, Frame Differencing & Optical Flow", level=2)
    p = doc.add_paragraph()
    p.add_run(
        "Video segmentation isolates moving foreground objects from static or dynamic backgrounds across time:\n\n"
        "1. Temporal Frame Differencing:\n"
        "Computes the absolute difference between two consecutive frames:\n"
        "       D_t(x, y) = | I_t(x, y) - I_{t-1}(x, y) | > T_threshold\n"
        "Advantage: Extremely fast, highly adaptive to sudden lighting shifts. Drawback: Produces 'ghosting' behind moving objects and hollow interiors for uniformly shaded objects.\n\n"
        "2. Background Subtraction:\n"
        "Compares the current frame with a continuously maintained statistical background model B_t(x, y):\n"
        "• Running Gaussian Average:\n"
        "       B_t(x, y) = (1 - alpha) * B_{t-1}(x, y) + alpha * I_t(x, y)\n"
        "  where alpha in (0, 1) is the learning rate.\n"
        "• Gaussian Mixture Model (GMM - Stauffer & Grimson): Models the distribution of each individual pixel using K (typically 3 to 5) "
        "  Gaussian probability densities. Handles complex multimodal backgrounds (such as swaying tree branches, ripples on water surfaces, and flickering monitors).\n\n"
        "3. Optical Flow (Motion Field Estimation):\n"
        "Computes the apparent 2D velocity vector field (u, v) = (dx/dt, dy/dt) based on the Optical Flow Brightness Constancy Equation:\n"
        "       Ix * u + Iy * v + It = 0\n"
        "where Ix, Iy are spatial derivatives and It is the temporal derivative.\n"
        "• Lucas-Kanade Method: Solves this under-determined problem by assuming flow is constant within a small local spatial window.\n"
        "• Horn-Schunck Method: Introduces a global smoothness constraint across the entire velocity field."
    )

    # 5.5 Object Detection & Tracking in Video Applications
    doc.add_heading("5.5 Object Detection, Tracking & Real-World Video Applications", level=2)
    p = doc.add_paragraph()
    p.add_run(
        "A. Object Detection:\n"
        "Identifies candidate objects within individual frames using background subtraction masks, Histogram of Oriented Gradients (HOG) + SVM, "
        "or deep learning networks (YOLO, SSD) to output bounding boxes (x, y, w, h).\n\n"
        "B. Object Tracking Across Consecutive Frames:\n"
        "Maintains object identity (ID), trajectory, and motion parameters over time:\n"
        "1. Centroid & IoU Association: Associates bounding boxes across frames using Intersection-over-Union and the Hungarian algorithm.\n"
        "2. Mean-Shift & CamShift Tracking: Non-parametric density gradient estimators that iteratively track the peak of a color probability distribution.\n"
        "3. Kalman Filter (Bayesian State-Space Tracking):\n"
        "Operates recursively in two alternating steps to estimate state vector x_k = [x, y, v_x, v_y]^T under measurement and process noise:\n"
        "• Prediction Step: Predicts the object's next position based on Newtonian physics:\n"
        "       x_hat_{k|k-1} = F * x_hat_{k-1} ;   P_{k|k-1} = F * P_{k-1} * F^T + Q\n"
        "• Update Step: Corrects the state prediction using the newly observed detector measurement z_k:\n"
        "       K_k = P_{k|k-1} * H^T * [ H * P_{k|k-1} * H^T + R ]^(-1)\n"
        "       x_hat_k = x_hat_{k|k-1} + K_k * [ z_k - H * x_hat_{k|k-1} ]\n"
        "Crucial Advantage: Bridges transient occlusions (e.g., when a traffic sign or vehicle passes temporarily behind a pole or tree).\n\n"
        "C. Critical Real-World Video Processing Applications:\n"
        "• Autonomous Driving & ADAS: Real-time traffic sign recognition, forward collision warning, pedestrian trajectory projection.\n"
        "• Intelligent Transportation Systems (ITS): Automatic Number Plate Recognition (ANPR), intersection flow rate optimization.\n"
        "• Automated Video Surveillance: Perimeter intrusion detection, unattended baggage alerts, crowd density estimation."
    )
    
    # ------------------ CONCLUSION / CERTIFICATION BOX ------------------
    doc.add_paragraph()
    cert_tbl = doc.add_table(rows=1, cols=1)
    cert_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    c_cert = cert_tbl.cell(0, 0)
    c_cert.width = Inches(6.5)
    set_cell_background(c_cert, "F8FAFC")
    set_cell_margins(c_cert, top=100, bottom=100, left=150, right=150)
    p_cert = c_cert.paragraphs[0]
    p_cert.add_run("ACADEMIC DECLARATION & INTEGRITY CERTIFICATE\n").bold = True
    p_cert.add_run(
        f"I, {student_name}, hereby certify that the comprehensive theoretical, mathematical, and algorithmic "
        f"solutions presented in this document represent thorough analytical research across Units I to V of the "
        f"Digital Image Processing (DIP) syllabus. All mathematical equations, transform formulations, and spatial "
        f"algorithms have been cross-verified with standard research literature.\n\n"
        f"Candidate Signature: {student_name}                     Date: November 2026\n"
        f"Department of Computer Science & Engineering • Academic Session 2026"
    )

    doc.save(filename)
    print(f"[✓] Document successfully generated: {filename} ({os.path.getsize(filename)/1024:.1f} KB)")

def main():
    print("=" * 60)
    print(" GENERATING CUSTOM DIP LONG ANSWER WORD DOCUMENTS ")
    print("=" * 60)
    
    # File 1: Piyush Shahi (Classic Corporate Navy Blue theme)
    build_student_document(
        filename="DIP_Long_Answer_Questions_Piyush_Shahi.docx",
        student_name="Piyush Shahi",
        student_role="Lead Developer & System Architect",
        theme_color_hex="1E3A8A", # Deep Navy
        header_bg_hex="1E3A8A",
        font_name="Calibri"
    )
    
    # File 2: Nandini Mishra (Elegant Academic Deep Teal theme)
    build_student_document(
        filename="DIP_Long_Answer_Questions_Nandini_Mishra.docx",
        student_name="Nandini Mishra",
        student_role="Color Space & Analytical Modeling Specialist",
        theme_color_hex="0F766E", # Deep Teal
        header_bg_hex="0F766E",
        font_name="Calibri"
    )

if __name__ == "__main__":
    main()
