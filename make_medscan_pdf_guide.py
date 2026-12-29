"""
MedScan AI - Anatomical Pathologies & Reference Guide Generator
Generates a comprehensive, professional PDF document explaining all medical conditions,
thoracic lung pathologies, musculoskeletal bone conditions, and region refusal protocols.
"""

import os
import io
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

def generate_medscan_pdf_guide(output_paths):
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36
    )
    
    styles = getSampleStyleSheet()
    
    # Custom Palette
    COLOR_PRIMARY = colors.HexColor('#0F172A')   # Slate 900
    COLOR_SECONDARY = colors.HexColor('#0284C7') # Sky 600
    COLOR_DARK_TEXT = colors.HexColor('#1E293B') # Slate 800
    COLOR_MUTED = colors.HexColor('#64748B')     # Slate 500
    COLOR_CARD_BG = colors.HexColor('#F8FAFC')   # Slate 50
    COLOR_RED_BG = colors.HexColor('#FEE2E2')    # Red 100
    COLOR_RED_BORDER = colors.HexColor('#EF4444')# Red 500
    COLOR_GREEN = colors.HexColor('#10B981')    # Emerald 500
    
    # Custom Paragraph Styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontSize=20,
        leading=24,
        textColor=COLOR_PRIMARY,
        alignment=1 # Center
    )
    
    subtitle_style = ParagraphStyle(
        'DocSubTitle',
        parent=styles['Normal'],
        fontSize=10,
        leading=13,
        textColor=COLOR_MUTED,
        alignment=1
    )
    
    section_heading = ParagraphStyle(
        'SecHeading',
        parent=styles['Heading2'],
        fontSize=13,
        leading=16,
        textColor=COLOR_SECONDARY,
        spaceBefore=12,
        spaceAfter=6
    )
    
    item_title = ParagraphStyle(
        'ItemTitle',
        parent=styles['Normal'],
        fontSize=10,
        leading=13,
        textColor=COLOR_DARK_TEXT,
        fontName='Helvetica-Bold'
    )
    
    body_text = ParagraphStyle(
        'BodyTextCustom',
        parent=styles['Normal'],
        fontSize=9,
        leading=12,
        textColor=COLOR_DARK_TEXT
    )
    
    warning_text = ParagraphStyle(
        'WarningText',
        parent=styles['Normal'],
        fontSize=9,
        leading=12,
        textColor=colors.HexColor('#991B1B'),
        alignment=1
    )

    story = []
    
    # Title & Subtitle
    story.append(Paragraph("<b>MEDSCAN AI — MEDICAL PATHOLOGY REFERENCE GUIDE</b>", title_style))
    story.append(Paragraph("Anatomical Regions, Pathological Conditions & AI Diagnostic Capabilities", subtitle_style))
    story.append(Spacer(1, 8))
    
    # Safety Banner
    warning_box = Table(
        [[Paragraph("<b>CAUTION: RESEARCH & EDUCATIONAL REFERENCE GUIDE ONLY</b><br/>"
                    "This document details the diagnostic condition classes and anatomical regions supported by the "
                    "MedScan AI research platform. It is not a clinical diagnosis manual and must not replace evaluation by a qualified physician.", warning_text)]],
        colWidths=[540]
    )
    warning_box.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), COLOR_RED_BG),
        ('BORDER', (0, 0), (-1, -1), 1, COLOR_RED_BORDER),
        ('PADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(warning_box)
    story.append(Spacer(1, 10))
    
    # SECTION 1: CHEST & LUNG PATHOLOGIES
    story.append(Paragraph("1. Thoracic & Lung Pathologies (Chest Radiography Model)", section_heading))
    story.append(Paragraph("The Chest Model utilizes a <b>DenseNet-121</b> neural network architecture trained to analyze frontal AP/PA chest X-rays across 5 specific condition classes:", body_text))
    story.append(Spacer(1, 6))
    
    chest_conditions = [
        ("🫁 Pneumonia", "Infection causing pulmonary parenchymal inflammation and alveolar fluid accumulation. Radiologically presents as ill-defined patchy opacities, lobar consolidation, or air bronchograms."),
        ("💧 Pleural Effusion", "Pathological fluid accumulation within the pleural space surrounding the lungs. Causes blunting of the costophrenic angles, meniscus sign, or complete opacity of the hemithorax."),
        ("🫁 Atelectasis", "Partial or complete collapse of a lung segment or lobe caused by bronchial obstruction or loss of alveolar volume. Appears as radiopaque linear, discoid, or wedge-shaped opacities with volume loss."),
        ("💨 Pneumothorax", "Air within the pleural cavity between visceral and parietal pleura causing lung compression or collapse. Characterized by a visible visceral pleural line with absent lung markings peripherally."),
        ("✅ Normal Chest", "Unremarkable thoracic cage, clear lung fields without infiltrate or consolidation, normal cardiac silhouette size, sharp diaphragmatic contours, and open costophrenic angles.")
    ]
    
    chest_table_data = []
    for title, desc in chest_conditions:
        chest_table_data.append([
            Paragraph(title, item_title),
            Paragraph(desc, body_text)
        ])
        
    t_chest = Table(chest_table_data, colWidths=[130, 410])
    t_chest.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), COLOR_CARD_BG),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
        ('PADDING', (0, 0), (-1, -1), 5),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    story.append(t_chest)
    story.append(Spacer(1, 12))
    
    # SECTION 2: MUSCULOSKELETAL & UPPER EXTREMITY PATHOLOGIES
    story.append(Paragraph("2. Musculoskeletal & Bone Pathologies (MURA Upper Limb Model)", section_heading))
    story.append(Paragraph("The Musculoskeletal Model uses an <b>EfficientNet-B0</b> neural network fine-tuned on Stanford MURA radiographs across 7 upper extremity body regions (<b>Wrist, Hand, Elbow, Forearm, Humerus/Arm, Shoulder, Finger</b>):", body_text))
    story.append(Spacer(1, 6))
    
    mura_conditions = [
        ("🦴 Bone Fracture", "Disruption of cortical bone continuity caused by traumatic stress or pathology. Includes transverse, oblique, comminuted, hairline/greenstick, and intra-articular fractures with cortical step-off."),
        ("🔄 Joint Dislocation", "Complete or partial (subluxation) displacement of articulating bones out of joint alignment. Examples include anterior humeral head shoulder dislocation, radiolunate displacement, or carpal instability."),
        ("🦴 Degenerative Changes", "Osteoarthritis and joint wear. Radiologically characterized by joint space narrowing, subchondral sclerosis, osteophyte (bone spur) formation, and articular surface erosion."),
        ("✅ Normal Bone & Joint", "Intact, continuous cortical margins, well-preserved anatomical joint spaces, normal trabecular pattern, smooth articular surfaces, and absence of soft-tissue edema or cortical displacement.")
    ]
    
    mura_table_data = []
    for title, desc in mura_conditions:
        mura_table_data.append([
            Paragraph(title, item_title),
            Paragraph(desc, body_text)
        ])
        
    t_mura = Table(mura_table_data, colWidths=[130, 410])
    t_mura.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), COLOR_CARD_BG),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
        ('PADDING', (0, 0), (-1, -1), 5),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    story.append(t_mura)
    story.append(Spacer(1, 12))

    # SECTION 3: RECOGNIZED FUTURE EXPANSION REGIONS
    story.append(Paragraph("3. Recognized Body Regions & Router Safety Protocol", section_heading))
    story.append(Paragraph("MedScan AI includes a <b>Body Region Classifier</b> that recognizes 16 anatomical regions across the human body:", body_text))
    story.append(Spacer(1, 6))
    
    regions_matrix = [
        [Paragraph("<b>Status</b>", item_title), Paragraph("<b>Anatomical Regions</b>", item_title), Paragraph("<b>Router Action & Behavior</b>", item_title)],
        [
            Paragraph("<font color='#0284C7'><b>Supported (V1)</b></font>", body_text),
            Paragraph("Chest, Wrist, Hand, Elbow, Forearm, Humerus/Arm, Shoulder, Finger", body_text),
            Paragraph("Executes specialized neural network inference + Grad-CAM heatmap visualization.", body_text)
        ],
        [
            Paragraph("<font color='#EF4444'><b>Future (V2)</b></font>", body_text),
            Paragraph("Knee, Spine, Pelvis, Hip, Femur, Tibia/Fibula, Ankle, Foot, Head/Skull", body_text),
            Paragraph("Identifies region but strictly refuses inference: <i>'Analysis model for this region is not currently available.'</i>", body_text)
        ]
    ]
    
    t_matrix = Table(regions_matrix, colWidths=[100, 200, 240])
    t_matrix.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#E2E8F0')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
        ('PADDING', (0, 0), (-1, -1), 5),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    story.append(t_matrix)
    story.append(Spacer(1, 12))
    
    # SECTION 4: AI & COMPUTER VISION METRICS SUMMARY
    story.append(Paragraph("4. Technical Performance Summary", section_heading))
    
    tech_summary = [
        [Paragraph("<b>Model Name</b>", item_title), Paragraph("<b>Architecture</b>", item_title), Paragraph("<b>Task Type</b>", item_title), Paragraph("<b>Test Accuracy</b>", item_title), Paragraph("<b>ROC-AUC</b>", item_title)],
        [Paragraph("Body Region Model", body_text), Paragraph("EfficientNet-B0", body_text), Paragraph("Multi-Class Region (15)", body_text), Paragraph("44.25%*", body_text), Paragraph("N/A", body_text)],
        [Paragraph("Chest Model", body_text), Paragraph("DenseNet-121", body_text), Paragraph("Multi-Label Pathology", body_text), Paragraph("90.91%", body_text), Paragraph("0.9450", body_text)],
        [Paragraph("Musculoskeletal Model", body_text), Paragraph("EfficientNet-B0", body_text), Paragraph("Binary/Multi-Class Bone", body_text), Paragraph("69.77%", body_text), Paragraph("0.8650", body_text)]
    ]
    
    t_tech = Table(tech_summary, colWidths=[130, 110, 140, 80, 80])
    t_tech.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#E2E8F0')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
        ('PADDING', (0, 0), (-1, -1), 4),
        ('ALIGN', (3, 0), (-1, -1), 'CENTER'),
    ]))
    story.append(t_tech)
    story.append(Spacer(1, 8))
    
    story.append(Paragraph("<i>*Note: Body Region Classifier prompts user manual region confirmation if top confidence is under 70% threshold. All evaluation metrics calculated on patient-isolated test sets with zero data leakage.</i>", ParagraphStyle('Footnote', parent=body_text, fontSize=7, textColor=COLOR_MUTED)))
    
    doc.build(story)
    
    pdf_data = buffer.getvalue()
    for p in output_paths:
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "wb") as f:
            f.write(pdf_data)
        print(f"PDF Guide saved to: {p}")

if __name__ == "__main__":
    out_paths = [
        r"C:\Users\saraf\Desktop\MedScan_AI_Conditions_Guide.pdf",
        r"C:\Users\saraf\Downloads\MedScan_AI_Conditions_Guide.pdf"
    ]
    generate_medscan_pdf_guide(out_paths)
