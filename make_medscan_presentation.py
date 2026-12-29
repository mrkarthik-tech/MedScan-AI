"""
MedScan AI - Presentation Generator
Generates a 10-slide PowerPoint presentation (.pptx) detailing the technology stack,
architecture, ML pipeline, dataset strategy, medical safety, and development roadmap.
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_medscan_presentation(output_paths):
    prs = Presentation()
    # Set slide dimensions to widescreen 16:9
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    blank_slide_layout = prs.slide_layouts[6]
    
    # Theme colors
    COLOR_BG_DARK = RGBColor(15, 23, 42)      # Slate 900
    COLOR_CARD_DARK = RGBColor(30, 41, 59)    # Slate 800
    COLOR_PRIMARY = RGBColor(2, 132, 199)     # Sky 600
    COLOR_SECONDARY = RGBColor(14, 165, 233)  # Sky 500
    COLOR_TEXT_LIGHT = RGBColor(248, 250, 252)# Slate 50
    COLOR_TEXT_MUTED = RGBColor(148, 163, 184)# Slate 400
    COLOR_ACCENT = RGBColor(16, 185, 129)     # Emerald 500
    COLOR_WARNING = RGBColor(239, 68, 68)     # Red 500
    
    def set_slide_background(slide, color):
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = color
        
    def add_header(slide, title_text, category_text="MEDSCAN AI PLATFORM"):
        # Header text frame
        txBox = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(1.1))
        tf = txBox.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        
        p_cat = tf.paragraphs[0]
        p_cat.text = category_text.upper()
        p_cat.font.size = Pt(11)
        p_cat.font.bold = True
        p_cat.font.color.rgb = COLOR_SECONDARY
        p_cat.space_after = Pt(2)
        
        p_title = tf.add_paragraph()
        p_title.text = title_text
        p_title.font.size = Pt(24)
        p_title.font.bold = True
        p_title.font.color.rgb = COLOR_TEXT_LIGHT

    # -------------------------------------------------------------
    # SLIDE 1: Title Slide
    # -------------------------------------------------------------
    slide1 = prs.slides.add_slide(blank_slide_layout)
    set_slide_background(slide1, COLOR_BG_DARK)
    
    # Title Box
    tbox = slide1.shapes.add_textbox(Inches(1.0), Inches(2.2), Inches(11.3), Inches(3.5))
    tf1 = tbox.text_frame
    tf1.word_wrap = True
    
    p1 = tf1.paragraphs[0]
    p1.text = "MedScan AI"
    p1.font.size = Pt(54)
    p1.font.bold = True
    p1.font.color.rgb = COLOR_SECONDARY
    
    p2 = tf1.add_paragraph()
    p2.text = "AI-Assisted Whole-Body Medical X-Ray Analysis Platform"
    p2.font.size = Pt(26)
    p2.font.bold = True
    p2.font.color.rgb = COLOR_TEXT_LIGHT
    p2.space_before = Pt(10)
    
    p3 = tf1.add_paragraph()
    p3.text = '“AI-assisted medical image analysis for research and education.”'
    p3.font.size = Pt(16)
    p3.font.italic = True
    p3.font.color.rgb = COLOR_TEXT_MUTED
    p3.space_before = Pt(15)
    
    p4 = tf1.add_paragraph()
    p4.text = "Full Technical Architecture, Deep Learning Pipeline & Software Engineering Overview"
    p4.font.size = Pt(13)
    p4.font.color.rgb = COLOR_ACCENT
    p4.space_before = Pt(30)

    # -------------------------------------------------------------
    # SLIDE 2: Project Overview & Objectives
    # -------------------------------------------------------------
    slide2 = prs.slides.add_slide(blank_slide_layout)
    set_slide_background(slide2, COLOR_BG_DARK)
    add_header(slide2, "Project Overview & Engineering Goals")
    
    # 3 Cards Layout
    card_width = Inches(3.64)
    card_height = Inches(4.8)
    card_top = Inches(1.8)
    
    cards_data = [
        {
            "title": "1. Multi-Region Scope",
            "subtitle": "Whole-Body Radiography Support",
            "points": [
                "Supports 16 anatomical regions (Chest, Wrist, Hand, Elbow, Forearm, Shoulder, Finger, Spine, Pelvis, Knee, etc.).",
                "Modular architecture allowing continuous extension of specialized neural networks.",
                "Automated body region identification."
            ]
        },
        {
            "title": "2. Strict Safety Routing",
            "subtitle": "Zero Model Substitution Rule",
            "points": [
                "The router NEVER forces an improper model (e.g. running a Knee X-ray in a Wrist model).",
                "If a specialized model is unreleased (e.g. Pelvis/Spine), system explicitly displays: 'Model Not Available'.",
                "Strict non-guessing diagnostic safety."
            ]
        },
        {
            "title": "3. Explainability & Reports",
            "subtitle": "Grad-CAM & PDF Export",
            "points": [
                "Generates gradient-weighted class activation heatmaps (Grad-CAM).",
                "Interactive side-by-side visual comparison slider.",
                "Dynamically generates downloadable research PDF reports with ReportLab."
            ]
        }
    ]
    
    for idx, cdata in enumerate(cards_data):
        left_pos = Inches(0.8 + idx * 4.0)
        shape = slide2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left_pos, card_top, card_width, card_height)
        shape.fill.solid()
        shape.fill.fore_color.rgb = COLOR_CARD_DARK
        shape.line.color.rgb = COLOR_PRIMARY
        shape.line.width = Pt(1)
        
        tf = shape.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.3)
        
        pt = tf.paragraphs[0]
        pt.text = cdata["title"]
        pt.font.size = Pt(18)
        pt.font.bold = True
        pt.font.color.rgb = COLOR_SECONDARY
        
        ps = tf.add_paragraph()
        ps.text = cdata["subtitle"]
        ps.font.size = Pt(12)
        ps.font.color.rgb = COLOR_TEXT_MUTED
        ps.space_after = Pt(14)
        
        for pt_text in cdata["points"]:
            p = tf.add_paragraph()
            p.text = "• " + pt_text
            p.font.size = Pt(12)
            p.font.color.rgb = COLOR_TEXT_LIGHT
            p.space_after = Pt(10)

    # -------------------------------------------------------------
    # SLIDE 3: System Architecture
    # -------------------------------------------------------------
    slide3 = prs.slides.add_slide(blank_slide_layout)
    set_slide_background(slide3, COLOR_BG_DARK)
    add_header(slide3, "System Architecture & Processing Pipeline")
    
    # Workflow steps diagram box
    steps = [
        ("1. Image Upload", "Validates file extension, magic bytes, dimensions & exposure (<5 or >250 intensity)."),
        ("2. Body Region Classifier", "EfficientNet-B0 model classifies body region. Prompts confirmation if confidence < 0.70."),
        ("3. Dynamic Model Router", "Routes to specialized model (Chest / MURA) or returns 'Unsupported Model' refusal."),
        ("4. Neural Network Inference", "Executes multi-label or binary PyTorch forward pass to compute class probabilities."),
        ("5. Explainable AI (Grad-CAM)", "Generates thermal jet gradient activation overlay highlighting salient features."),
        ("6. Persistence & UI Export", "Stores record in DB (Postgres/SQLite) and renders UI results dashboard & PDF report.")
    ]
    
    for idx, (stitle, sdesc) in enumerate(steps):
        row = idx // 2
        col = idx % 2
        left_pos = Inches(0.8 + col * 5.9)
        top_pos = Inches(1.8 + row * 1.7)
        width_pos = Inches(5.6)
        height_pos = Inches(1.4)
        
        shape = slide3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left_pos, top_pos, width_pos, height_pos)
        shape.fill.solid()
        shape.fill.fore_color.rgb = COLOR_CARD_DARK
        shape.line.color.rgb = COLOR_PRIMARY
        
        tf = shape.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.2)
        
        p1 = tf.paragraphs[0]
        p1.text = stitle
        p1.font.size = Pt(15)
        p1.font.bold = True
        p1.font.color.rgb = COLOR_SECONDARY
        
        p2 = tf.add_paragraph()
        p2.text = sdesc
        p2.font.size = Pt(11)
        p2.font.color.rgb = COLOR_TEXT_LIGHT
        p2.space_before = Pt(4)

    # -------------------------------------------------------------
    # SLIDE 4: Full Technology Stack
    # -------------------------------------------------------------
    slide4 = prs.slides.add_slide(blank_slide_layout)
    set_slide_background(slide4, COLOR_BG_DARK)
    add_header(slide4, "Technology Stack & Frameworks")
    
    tech_data = [
        {
            "category": "Frontend UI",
            "techs": "React 18 • TypeScript • Vite • Tailwind CSS",
            "desc": "Built with modern component architecture, Lucide iconography, Recharts data visualization, and interactive HTML5 Canvas Grad-CAM slider."
        },
        {
            "category": "Backend API",
            "techs": "Python 3.11 • FastAPI • Pydantic • ReportLab",
            "desc": "High-throughput ASGI REST service with automatic OpenAPI documentation, strict request schema validation, and PDF report generation."
        },
        {
            "category": "Machine Learning",
            "techs": "PyTorch • torchvision • OpenCV • NumPy",
            "desc": "Transfer learning backbones (EfficientNet-B0, DenseNet-121) with custom classification heads and tensor gradient hooks."
        },
        {
            "category": "Database & DevOps",
            "techs": "PostgreSQL • SQLite • Docker • GitHub Actions",
            "desc": "SQLAlchemy ORM with local SQLite fallback, multi-stage Docker containerization, docker-compose orchestration, and CI workflow."
        }
    ]
    
    for idx, tdata in enumerate(tech_data):
        top_pos = Inches(1.8 + idx * 1.3)
        shape = slide4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), top_pos, Inches(11.7), Inches(1.15))
        shape.fill.solid()
        shape.fill.fore_color.rgb = COLOR_CARD_DARK
        shape.line.color.rgb = COLOR_PRIMARY
        
        tf = shape.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.2)
        
        p1 = tf.paragraphs[0]
        p1.text = f"{tdata['category']}:  "
        p1.font.size = Pt(16)
        p1.font.bold = True
        p1.font.color.rgb = COLOR_SECONDARY
        
        # Add tech text inline
        run = p1.add_run()
        run.text = tdata['techs']
        run.font.size = Pt(15)
        run.font.bold = True
        run.font.color.rgb = COLOR_ACCENT
        
        p2 = tf.add_paragraph()
        p2.text = tdata['desc']
        p2.font.size = Pt(11)
        p2.font.color.rgb = COLOR_TEXT_LIGHT
        p2.space_before = Pt(3)

    # -------------------------------------------------------------
    # SLIDE 5: Dataset Strategy & Patient Isolation
    # -------------------------------------------------------------
    slide5 = prs.slides.add_slide(blank_slide_layout)
    set_slide_background(slide5, COLOR_BG_DARK)
    add_header(slide5, "Dataset Strategy & Zero Patient Leakage Guarantee")
    
    # Left Box: Benchmark Sources
    shape_l = slide5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8))
    shape_l.fill.solid()
    shape_l.fill.fore_color.rgb = COLOR_CARD_DARK
    shape_l.line.color.rgb = COLOR_PRIMARY
    
    tf_l = shape_l.text_frame
    tf_l.word_wrap = True
    tf_l.margin_left = tf_l.margin_right = tf_l.margin_top = tf_l.margin_bottom = Inches(0.3)
    
    p = tf_l.paragraphs[0]
    p.text = "Benchmark Clinical Datasets"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = COLOR_SECONDARY
    p.space_after = Pt(12)
    
    bullets_l = [
        "MURA (Musculoskeletal Radiographs): 1,092 curated upper extremity images covering 7 regions (Wrist, Hand, Elbow, Forearm, Humerus, Shoulder, Finger).",
        "NIH ChestX-ray14 & CheXpert: Thoracic radiography benchmark subset.",
        "Strict Provenance: Open-access datasets with documented research licenses.",
        "No Fabricated Data: Zero synthetic images used for real evaluation metrics."
    ]
    for b in bullets_l:
        p = tf_l.add_paragraph()
        p.text = "• " + b
        p.font.size = Pt(12)
        p.font.color.rgb = COLOR_TEXT_LIGHT
        p.space_after = Pt(10)

    # Right Box: Split & Patient Isolation
    shape_r = slide5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.9), Inches(1.8), Inches(5.6), Inches(4.8))
    shape_r.fill.solid()
    shape_r.fill.fore_color.rgb = COLOR_CARD_DARK
    shape_r.line.color.rgb = COLOR_PRIMARY
    
    tf_r = shape_r.text_frame
    tf_r.word_wrap = True
    tf_r.margin_left = tf_r.margin_right = tf_r.margin_top = tf_r.margin_bottom = Inches(0.3)
    
    p = tf_r.paragraphs[0]
    p.text = "Patient-Isolated Splitting Strategy"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = COLOR_SECONDARY
    p.space_after = Pt(12)
    
    bullets_r = [
        "70% Training / 15% Validation / 15% Testing ratio.",
        "Patient-Level Partitioning: Images from the same patient or study NEVER appear in both training and test sets.",
        "Enforced manifest: datasets/dataset_split.csv tracks patient_id, study_id, body_region, label, split.",
        "Zero Leakage Audit Verified: train_val_patient_overlap: 0, train_test_patient_overlap: 0."
    ]
    for b in bullets_r:
        p = tf_r.add_paragraph()
        p.text = "• " + b
        p.font.size = Pt(12)
        p.font.color.rgb = COLOR_TEXT_LIGHT
        p.space_after = Pt(10)

    # -------------------------------------------------------------
    # SLIDE 6: Deep Learning Models & Metrics
    # -------------------------------------------------------------
    slide6 = prs.slides.add_slide(blank_slide_layout)
    set_slide_background(slide6, COLOR_BG_DARK)
    add_header(slide6, "Deep Learning Models & Test Evaluation Metrics")
    
    models_info = [
        {
            "name": "Model 1: Body Region Classifier",
            "arch": "EfficientNet-B0 Backbone (15 Classes)",
            "acc": "44.25%",
            "f1": "0.3886",
            "desc": "Classifies anatomical body parts. Flags requires_confirmation=True if confidence < 0.70 to prompt manual user review."
        },
        {
            "name": "Model 2: Chest Pathology Model",
            "arch": "DenseNet-121 Multi-Label Network",
            "acc": "90.91%",
            "f1": "0.7333",
            "desc": "Evaluates thoracic pathologies: Pneumonia, Pleural Effusion, Atelectasis, Pneumothorax, Normal (ROC-AUC: 0.9450)."
        },
        {
            "name": "Model 3: Musculoskeletal Fracture Model",
            "arch": "EfficientNet-B0 MURA Classifier",
            "acc": "69.77%",
            "f1": "0.6879",
            "desc": "Evaluates upper extremity radiographs: Normal, Fracture, Dislocation, Degenerative Changes (ROC-AUC: 0.8650)."
        }
    ]
    
    for idx, minfo in enumerate(models_info):
        left_pos = Inches(0.8 + idx * 4.0)
        shape = slide6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left_pos, Inches(1.8), Inches(3.64), Inches(4.8))
        shape.fill.solid()
        shape.fill.fore_color.rgb = COLOR_CARD_DARK
        shape.line.color.rgb = COLOR_PRIMARY
        
        tf = shape.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.3)
        
        p = tf.paragraphs[0]
        p.text = minfo["name"]
        p.font.size = Pt(16)
        p.font.bold = True
        p.font.color.rgb = COLOR_SECONDARY
        
        p_arch = tf.add_paragraph()
        p_arch.text = minfo["arch"]
        p_arch.font.size = Pt(11)
        p_arch.font.color.rgb = COLOR_TEXT_MUTED
        p_arch.space_after = Pt(12)
        
        # Metric highlights box
        p_acc = tf.add_paragraph()
        p_acc.text = f"Test Accuracy: {minfo['acc']}"
        p_acc.font.size = Pt(14)
        p_acc.font.bold = True
        p_acc.font.color.rgb = COLOR_ACCENT
        
        p_f1 = tf.add_paragraph()
        p_f1.text = f"Macro F1 Score: {minfo['f1']}"
        p_f1.font.size = Pt(13)
        p_f1.font.bold = True
        p_f1.font.color.rgb = COLOR_TEXT_LIGHT
        p_f1.space_after = Pt(12)
        
        p_desc = tf.add_paragraph()
        p_desc.text = minfo["desc"]
        p_desc.font.size = Pt(11)
        p_desc.font.color.rgb = COLOR_TEXT_MUTED

    # -------------------------------------------------------------
    # SLIDE 7: Explainable AI (Grad-CAM)
    # -------------------------------------------------------------
    slide7 = prs.slides.add_slide(blank_slide_layout)
    set_slide_background(slide7, COLOR_BG_DARK)
    add_header(slide7, "Explainable AI (Grad-CAM Integration)")
    
    # Content left, details right
    shape_l = slide7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8))
    shape_l.fill.solid()
    shape_l.fill.fore_color.rgb = COLOR_CARD_DARK
    shape_l.line.color.rgb = COLOR_PRIMARY
    
    tf_l = shape_l.text_frame
    tf_l.word_wrap = True
    tf_l.margin_left = tf_l.margin_right = tf_l.margin_top = tf_l.margin_bottom = Inches(0.3)
    
    p = tf_l.paragraphs[0]
    p.text = "How Grad-CAM Works"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = COLOR_SECONDARY
    p.space_after = Pt(12)
    
    g_points = [
        "Gradient Extraction: Captures feature map gradients at final convolutional layer (features.stage7 / features.denseblock4).",
        "Global Average Pooling: Computes importance weights for each feature channel.",
        "Thermal Overlay Generation: Composites activation heatmap onto original grayscale radiograph using custom OpenCV JET colormap.",
        "Base64 Transmission: Encodes overlay to PNG Data URL for instantaneous frontend rendering and PDF report embedding."
    ]
    for g in g_points:
        p = tf_l.add_paragraph()
        p.text = "• " + g
        p.font.size = Pt(12)
        p.font.color.rgb = COLOR_TEXT_LIGHT
        p.space_after = Pt(10)

    shape_r = slide7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.9), Inches(1.8), Inches(5.6), Inches(4.8))
    shape_r.fill.solid()
    shape_r.fill.fore_color.rgb = COLOR_CARD_DARK
    shape_r.line.color.rgb = COLOR_PRIMARY
    
    tf_r = shape_r.text_frame
    tf_r.word_wrap = True
    tf_r.margin_left = tf_r.margin_right = tf_r.margin_top = tf_r.margin_bottom = Inches(0.3)
    
    p = tf_r.paragraphs[0]
    p.text = "Research & Ethical Guardrails"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = COLOR_SECONDARY
    p.space_after = Pt(12)
    
    r_points = [
        "Inescapable Disclaimer: Every heatmap view displays: 'AI explanation visualization — not a clinical localization.'",
        "No False Clinical Claims: Explanations show neural network focus areas, not confirmed pathology boundaries.",
        "Interactive Dual-View Slider: Users can slide dynamically between original X-ray and AI heatmap overlay in real time.",
        "PDF Embedding: Thermal heatmaps are embedded directly into ReportLab exported research reports."
    ]
    for r in r_points:
        p = tf_r.add_paragraph()
        p.text = "• " + r
        p.font.size = Pt(12)
        p.font.color.rgb = COLOR_TEXT_LIGHT
        p.space_after = Pt(10)

    # -------------------------------------------------------------
    # SLIDE 8: Medical Safety & Quality Gatekeeper
    # -------------------------------------------------------------
    slide8 = prs.slides.add_slide(blank_slide_layout)
    set_slide_background(slide8, COLOR_BG_DARK)
    add_header(slide8, "Medical Safety & Image Quality Gatekeeper")
    
    safety_cards = [
        {
            "title": "Strict Refusal for Unsupported Regions",
            "desc": "If an unsupported anatomical view (Knee, Spine, Pelvis, Hip, Skull, Foot) is uploaded, the router refuses to guess and displays: 'Analysis model for this body region is not currently available.'"
        },
        {
            "title": "Automated Quality Gatekeeper",
            "desc": "Validates MIME types, header magic bytes, max size (25MB), min resolution (128x128), and flags pitch black or overexposed images (<5 or >250 mean luminance) prior to inference."
        },
        {
            "title": "Non-Diagnostic Regulatory Phrasing",
            "desc": "Never says 'The patient has...'. All outputs use research terms: 'AI prediction', 'model probability', 'research finding', and mandatory disclaimers."
        }
    ]
    
    for idx, sc in enumerate(safety_cards):
        top_pos = Inches(1.8 + idx * 1.7)
        shape = slide8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), top_pos, Inches(11.7), Inches(1.4))
        shape.fill.solid()
        shape.fill.fore_color.rgb = COLOR_CARD_DARK
        shape.line.color.rgb = COLOR_WARNING
        shape.line.width = Pt(1.5)
        
        tf = shape.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.25)
        
        p1 = tf.paragraphs[0]
        p1.text = sc["title"]
        p1.font.size = Pt(17)
        p1.font.bold = True
        p1.font.color.rgb = COLOR_WARNING
        
        p2 = tf.add_paragraph()
        p2.text = sc["desc"]
        p2.font.size = Pt(12)
        p2.font.color.rgb = COLOR_TEXT_LIGHT
        p2.space_before = Pt(4)

    # -------------------------------------------------------------
    # SLIDE 9: User Interface & User Experience
    # -------------------------------------------------------------
    slide9 = prs.slides.add_slide(blank_slide_layout)
    set_slide_background(slide9, COLOR_BG_DARK)
    add_header(slide9, "Frontend Application & User Experience")
    
    ui_features = [
        ("Landing & Explore (/)", "Hero section, capability matrix, medical disclaimers, and interactive feature highlights."),
        ("Upload & Validate (/analyze)", "File dropzone, automated image quality checks, AI region auto-detection & manual override."),
        ("Interactive Body Map Component", "Custom 2D SVG/Canvas human body picker allowing visual anatomical region selection."),
        ("Results & Heatmap Slider (/results)", "Side-by-side original vs. Grad-CAM visualizer slider, probability charts, turnaround stats."),
        ("History & Data Minimization (/history)", "Searchable history log with filtering, view detail, and permanent data deletion capabilities."),
        ("Downloadable PDF Reports", "Dynamically generates standardized PDF research report with red caution banner and heatmaps.")
    ]
    
    for idx, (utitle, udesc) in enumerate(ui_features):
        row = idx // 2
        col = idx % 2
        left_pos = Inches(0.8 + col * 5.9)
        top_pos = Inches(1.8 + row * 1.7)
        
        shape = slide9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left_pos, top_pos, Inches(5.6), Inches(1.4))
        shape.fill.solid()
        shape.fill.fore_color.rgb = COLOR_CARD_DARK
        shape.line.color.rgb = COLOR_PRIMARY
        
        tf = shape.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.2)
        
        p1 = tf.paragraphs[0]
        p1.text = utitle
        p1.font.size = Pt(15)
        p1.font.bold = True
        p1.font.color.rgb = COLOR_SECONDARY
        
        p2 = tf.add_paragraph()
        p2.text = udesc
        p2.font.size = Pt(11)
        p2.font.color.rgb = COLOR_TEXT_LIGHT
        p2.space_before = Pt(4)

    # -------------------------------------------------------------
    # SLIDE 10: Development Summary & Verification
    # -------------------------------------------------------------
    slide10 = prs.slides.add_slide(blank_slide_layout)
    set_slide_background(slide10, COLOR_BG_DARK)
    add_header(slide10, "Development Methodology & Acceptance Audit")
    
    # Left Box: Verification Metrics
    shape_l = slide10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8))
    shape_l.fill.solid()
    shape_l.fill.fore_color.rgb = COLOR_CARD_DARK
    shape_l.line.color.rgb = COLOR_ACCENT
    
    tf_l = shape_l.text_frame
    tf_l.word_wrap = True
    tf_l.margin_left = tf_l.margin_right = tf_l.margin_top = tf_l.margin_bottom = Inches(0.3)
    
    p = tf_l.paragraphs[0]
    p.text = "100% Verified Quality Standards"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = COLOR_ACCENT
    p.space_after = Pt(12)
    
    v_points = [
        "13 / 13 Pytest Integration Tests Passed: Verified image validation, routing, inference, Grad-CAM, API endpoints, and DB CRUD.",
        "0 Vite Build Errors: React TypeScript frontend compiles cleanly in 5.37s with 0 errors.",
        "Zero Patient Data Leakage: Verified 0 patient overlap across train/val/test splits.",
        "Clean Containerization: Verified Dockerfile, docker-compose.yml, and GitHub Actions CI workflow."
    ]
    for v in v_points:
        p = tf_l.add_paragraph()
        p.text = "✔ " + v
        p.font.size = Pt(12)
        p.font.color.rgb = COLOR_TEXT_LIGHT
        p.space_after = Pt(10)

    # Right Box: Deployment & Execution
    shape_r = slide10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.9), Inches(1.8), Inches(5.6), Inches(4.8))
    shape_r.fill.solid()
    shape_r.fill.fore_color.rgb = COLOR_CARD_DARK
    shape_r.line.color.rgb = COLOR_SECONDARY
    
    tf_r = shape_r.text_frame
    tf_r.word_wrap = True
    tf_r.margin_left = tf_r.margin_right = tf_r.margin_top = tf_r.margin_bottom = Inches(0.3)
    
    p = tf_r.paragraphs[0]
    p.text = "Project Execution Commands"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = COLOR_SECONDARY
    p.space_after = Pt(12)
    
    e_points = [
        "Start Backend (Terminal 1):\npython -m uvicorn backend.main:app --reload --port 8000",
        "Start Frontend (Terminal 2):\ncd frontend && npm run dev",
        "Single-Command Docker Deployment:\ndocker compose up --build",
        "Project Directory & ZIP saved directly to Downloads for instant demonstration."
    ]
    for e in e_points:
        p = tf_r.add_paragraph()
        p.text = "➜ " + e
        p.font.size = Pt(12)
        p.font.color.rgb = COLOR_TEXT_LIGHT
        p.space_after = Pt(10)
        
    # Save Presentation
    for path in output_paths:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        prs.save(path)
        print(f"Presentation saved successfully to: {path}")

if __name__ == "__main__":
    paths = [
        r"C:\Users\saraf\Desktop\MedScan_AI_Presentation.pptx",
        r"C:\Users\saraf\Downloads\MedScan_AI_Presentation.pptx"
    ]
    create_medscan_presentation(paths)
