# Smart Traffic Sign Detection & Segmentation System
A Real-World Digital Image Processing (DIP) Application for Autonomous Driving and Intelligent Transportation Systems (ITS)

---

## Slide 1: Project Overview & Team
**Capstone Project:** Design & Development of a Digital Image Processing Application for a Real-World Problem  
**Course:** Digital Image Processing (DIP)  
**Platform:** Python • OpenCV • Streamlit • NumPy  

### Team Members & Contributions
* **Piyush Shahi (Lead):** Problem Formulation, Project Report & Streamlit Architecture
* **Nandini Mishra:** HSV Color Space Modeling, Dual-Interval Red Calibration & 2D Chromaticity Plotting
* **Keshavi Garg:** Morphological Pipeline, Gradient Edge Operators (Sobel, Canny, Laplacian) & Hole Filling
* **Nitish Kumar:** Geometric Filtering, Douglas-Peucker Polygon Approximation & NMS Bounding Box Merging
* **Vishnu:** Normalized Cross-Correlation Template Matching, Multi-Condition Dataset & Quantitative Evaluation

---

## Slide 2: Real-World Problem & Motivation
### The Critical Challenge in Autonomous Driving
* **Accident Prevention:** Traffic signs provide critical regulatory, prohibitive, and warning commands. Missing a STOP sign or speed limit directly risks human life.
* **Environmental Variability:** Real-world driving involves harsh environmental degradation—dynamic daylight shifts, low-light night headlights, rain specularities, and heavy atmospheric haze.
* **Why Classical DIP?** Deep neural networks require high GPU compute ($>150\text{ W}$) and massive labeled training data. Classical Digital Image Processing executes deterministically at sub-10ms latency on low-power automotive CPUs ($<5\text{ W}$) with zero model training overhead.

---

## Slide 3: Color Space Processing: RGB vs. HSV
### Overcoming Illumination Variance in Traffic Environments
* **The Failure of RGB:** In RGB color space, chromaticity is entangled with luminance. A cloud passing or entering a tunnel shifts $R$, $G$, and $B$ channels simultaneously, destroying static thresholding boundaries.
* **The HSV Advantage:** HSV cleanly isolates chromatic information (Hue and Saturation) from ambient lighting intensity (Value).
* **The Dual-Interval Red Wrap-around Solution:** In OpenCV, 8-bit Hue is represented from $0$ to $180$. Pure red wraps around the origin ($0^\circ / 360^\circ$). We engineered a dual-interval union threshold:
  $$\text{Mask}_{\text{red}} = (H \in [0, 10]) \cup (H \in [165, 180]) \quad \text{with } S \ge 120, V \ge 70$$
* **Blue & Yellow Calibration:** Blue information boards are isolated at $H \in [102, 130]$ with $S \ge 130$ (eliminating sky bleed); warning signs are isolated at $H \in [15, 35]$.

---

## Slide 4: Morphology & Edge Detection Analysis
### Enhancing Mask Integrity & Boundary Extraction
* **Morphological Opening & Closing:**
  * Opening ($A \circ B = (A \ominus B) \oplus B$): Cleans high-frequency noise speckles and road surface artifacts.
  * Closing ($A \bullet B = (A \oplus B) \ominus B$): Fuses internal text gaps and seals broken sign boundaries.
* **Gradient Edge Detection Operators:**
  * **Sobel First Derivatives ($G_x, G_y$):** Directional gradient extraction sensitive to sign frame boundaries.
  * **Laplacian of Gaussian ($\nabla^2 f$):** Second derivative zero-crossings identifying omnidirectional boundaries.
  * **Canny Multi-Stage Detector:** 2D Gaussian smoothing, gradient calculation, non-maximum suppression, and dual-threshold hysteresis.
* **Edge Density Calibration:** Applying an edge threshold ($T \ge 50$) eliminated floating-point noise floors, reducing erroneous 90%+ edge densities down to true physical values: 3.87% (Sobel) and 1.47% (Canny).

---

## Slide 5: The Critical Breakthrough: Eliminating False Positives
### From 15 False Candidates Down to Exactly 4 Prominent Targets
* **The Problem:** Naive HSV thresholding detects colors, not semantic signs. Roadside flowers, tree leaves, lane paint, and inner sign text generated 15 false alarms.
* **The 5 Geometric Validation Filters:**
  1. **Minimum Area Threshold ($Area \ge 600\text{ px}$):** Immediately purges distant noise and leafy specks.
  2. **Solidity Clamping ($Solidity \ge 0.78$):** Discards ragged, jagged, and concave non-sign contours.
  3. **Aspect Ratio Filtering ($0.48 \le AR \le 2.30$):** Blocks horizontal asphalt lines and vertical lampposts.
  4. **Douglas-Peucker Polygonal Approximation ($\epsilon = 0.035 \times P$):**
     * Circles ($N \ge 8$ / high circularity): Speed Limit signs
     * Triangles ($N = 3$): Pedestrian Crossing / Warning signs
     * Octagons ($N = 8$): STOP signs
     * Rectangles ($N = 4$): Direction Information boards
  5. **Non-Maximum Suppression (NMS):** Merges concentric inner text and outer ring contours using $\text{IoU} \ge 0.35$ and containment $\ge 0.65$.

---

## Slide 6: End-to-End System Architecture
### Sequential Stage Pipeline Data Flow
```
[Input Camera / Video Frame]
           │
           ▼
[Color Space Conversion (RGB -> HSV)]
           │
           ▼
[Dual-Band HSV Thresholding (Red, Blue, Yellow)]
           │
           ▼
[Morphological Filtering & Hole Filling]
           │
           ▼
[Canny Edge Boundary & Contour Extraction]
           │
           ▼
[Geometric Validation & Douglas-Peucker Polygon Fit]
           │
           ▼
[Non-Maximum Suppression (NMS)]
           │
           ▼
[ROI Extraction & Normalized Cross-Correlation Template Matching]
           │
           ▼
[Real-Time HUD Telemetry & Bounding Box Overlay]
```

---

## Slide 7: Live Application Demonstration
### Professional Interactive Dashboard (Streamlit & OpenCV)
* **Dual Operation Modes:**
  * **Interactive Image Mode:** Live parameter tuning sliders for HSV bounds, Gaussian blur kernel size, Canny hysteresis thresholds, and minimum contour area.
  * **Continuous Video Mode:** 90-frame driving simulation with temporal bounding-box smoothing and HUD telemetry.
* **Analytical Inspector Tabs:**
  * **Tab 1: Pipeline Progression Grid:** 6-stage sequential comparison (Original, HSV, Color Mask, Morphological, Canny Edges, Annotated Detections).
  * **Tab 2: Color Space Histograms:** 3-channel RGB and HSV distribution profiles.
  * **Tab 3: Calibrated 2D Chromaticity Scatter:** Pixel-accurate Hue-Saturation clustering with decision boundary overlays.
  * **Tab 4: Edge Operator Comparison:** Visual and quantitative density analysis for Sobel, Laplacian, and Canny.
  * **Tab 5: Quantitative Benchmark & ROI Gallery:** Per-sign cropped badges with heuristic shape conformance scores.

---

## Slide 8: Quantitative Experimental Results
### Rigorous Benchmark Across Multi-Condition Road Dataset

| Performance Metric | Baseline Naive DIP | Our Enhanced DIP Pipeline | Industry Target |
| :--- | :---: | :---: | :---: |
| **Precision** | 26.67% (11 false alarms) | **100.00% (0 false alarms)** | $\ge 95\%$ |
| **Mean IoU (Localization)** | 62.40% | **95.66%** | $\ge 85\%$ |
| **Dice / F1 Score** | 76.85% | **97.74%** | $\ge 90\%$ |
| **Processing Latency** | 12.4 ms | **8.56 ms** | $\le 33\text{ ms}$ |
| **Throughput (FPS)** | ~80 FPS | **~117 FPS (CPU Only)** | $\ge 30\text{ FPS}$ |

* Tested across 7 environmental conditions: Daylight, Koschmieder Fog, Rain Streaks, Night Low-Light, Sensor Noise, and Cluttered Roadside Scenarios.

---

## Slide 9: Limitations & Future Enhancements
### Engineering Insights & Evolutionary Roadmap
* **Current Limitations:**
  * Extreme Sign Occlusion ($>60\%$ blocked by tree branches or large trucks).
  * Extreme Low Light beyond sensor dynamic range without infrared illumination.
  * Heuristic Conformance relies on template matching rather than multilingual text translation.
* **Future Work:**
  * **Deep Learning Hybrid Cascade:** Use classical DIP for ultra-fast, zero-power Region-of-Interest (ROI) proposals ($<5\text{ ms}$), passing cropped $48\times 48$ patches to a lightweight MobileNet/YOLO for multilingual classification.
  * **Kalman Filtering:** Implement temporal motion prediction for persistent multi-frame tracklets across high-speed driving.

---

## Slide 10: Conclusion & Academic Summary
### Key Contributions of This Project
* Designed and deployed a functional Digital Image Processing application solving real-world smart mobility and autonomous driving needs.
* Proved that rigorous geometric filtering (solidity, aspect ratio, Douglas-Peucker) and Non-Maximum Suppression eliminate classical color thresholding false alarms completely.
* Achieved **100% precision**, **95.66% mean IoU**, and **117 FPS real-time throughput** on standard consumer hardware.
* **Deliverables Completed:** Full Streamlit Cloud Web Application, 13-Chapter Academic Report, 10-Slide Presentation Deck, and Open-Source Codebase.

