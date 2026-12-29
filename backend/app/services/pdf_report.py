"""
MedScan AI - Research PDF Report Generator
Generates clean, professional research summary PDFs with
mandatory medical disclaimers, Grad-CAM overlays, and prediction metrics.
"""

import io
import os
import base64
from datetime import datetime
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image as RLImage
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from PIL import Image

def generate_analysis_pdf(analysis_dict: dict, original_image_bytes: bytes, overlay_b64: str = None) -> bytes:
    """
    Generates a standardized PDF research report using ReportLab.
    Returns the PDF raw bytes.
    """
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )
    
    styles = getSampleStyleSheet()
    
    # Custom styles
    header_style = ParagraphStyle(
        'HeaderStyle',
        parent=styles['Heading1'],
        fontSize=20,
        leading=24,
        textColor=colors.HexColor('#0F172A'),
        alignment=1 # Center
    )
    
    subhead_style = ParagraphStyle(
        'SubheadStyle',
        parent=styles['Normal'],
        fontSize=10,
        leading=14,
        textColor=colors.HexColor('#475569'),
        alignment=1
    )
    
    warning_box_style = ParagraphStyle(
        'WarningBoxStyle',
        parent=styles['Normal'],
        fontSize=10,
        leading=14,
        textColor=colors.HexColor('#991B1B'),
        alignment=1
    )
    
    title_style = ParagraphStyle(
        'SectionTitle',
        parent=styles['Heading2'],
        fontSize=13,
        leading=16,
        textColor=colors.HexColor('#1E293B'),
        spaceAfter=6
    )
    
    body_style = ParagraphStyle(
        'BodyDark',
        parent=styles['Normal'],
        fontSize=9,
        leading=12,
        textColor=colors.HexColor('#334155')
    )
    
    story = []
    
    # Header
    story.append(Paragraph("<b>MEDSCAN AI — RESEARCH ANALYSIS</b>", header_style))
    story.append(Paragraph("AI-Assisted Medical Imaging Analysis for Research & Education", subhead_style))
    story.append(Spacer(1, 10))
    
    # Mandatory Safety Banner
    warning_table = Table(
        [[Paragraph("<b>CAUTION: NOT A MEDICAL DIAGNOSIS</b><br/>"
                    "This AI-generated result is for research and educational purposes only. "
                    "It must NOT be used for clinical diagnosis, prescribing treatment, or replacing healthcare professionals.",
                    warning_box_style)]],
        colWidths=[530]
    )
    warning_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#FEE2E2')),
        ('BORDER', (0, 0), (-1, -1), 1, colors.HexColor('#EF4444')),
        ('PADDING', (0, 0), (-1, -1), 8),
        ('ROUNDEDCORNERS', [4, 4, 4, 4])
    ]))
    story.append(warning_table)
    story.append(Spacer(1, 15))
    
    # Metadata Info Table
    analysis_id = analysis_dict.get("id", "N/A")
    created_at = str(analysis_dict.get("created_at", datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")))
    region = str(analysis_dict.get("body_region", "N/A"))
    reg_conf = f"{float(analysis_dict.get('body_region_confidence', 0.0)) * 100:.1f}%"
    model_name = analysis_dict.get("model_name") or "N/A"
    model_ver = analysis_dict.get("model_version") or "N/A"
    proc_time = f"{analysis_dict.get('processing_time_ms', 0)} ms"
    
    info_data = [
        [Paragraph("<b>Analysis Reference ID:</b>", body_style), Paragraph(analysis_id, body_style),
         Paragraph("<b>Date & Time:</b>", body_style), Paragraph(created_at, body_style)],
        [Paragraph("<b>Identified Body Region:</b>", body_style), Paragraph(f"{region} ({reg_conf})", body_style),
         Paragraph("<b>Processing Turnaround:</b>", body_style), Paragraph(proc_time, body_style)],
        [Paragraph("<b>Analysis Model:</b>", body_style), Paragraph(model_name, body_style),
         Paragraph("<b>Model Version:</b>", body_style), Paragraph(model_ver, body_style)]
    ]
    
    info_table = Table(info_data, colWidths=[135, 130, 135, 130])
    info_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#F8FAFC')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
        ('PADDING', (0, 0), (-1, -1), 5),
    ]))
    story.append(info_table)
    story.append(Spacer(1, 15))
    
    # Findings & Probabilities
    story.append(Paragraph("<b>Model Probability Findings</b>", title_style))
    
    pred_label = analysis_dict.get("prediction") or "N/A"
    pred_prob = f"{float(analysis_dict.get('probability', 0.0)) * 100:.1f}%" if analysis_dict.get('probability') else "N/A"
    probabilities = analysis_dict.get("probabilities") or {}
    
    prob_rows = [
        [Paragraph("<b>Condition / Abnormality Category</b>", body_style),
         Paragraph("<b>AI Model Probability</b>", body_style),
         Paragraph("<b>Status Classification</b>", body_style)]
    ]
    
    if probabilities:
        for k, v in probabilities.items():
            prob_val = float(v)
            prob_str = f"{prob_val * 100:.1f}%"
            status_tag = "Elevated Likelihood" if prob_val >= 0.5 else "Low Likelihood"
            prob_rows.append([
                Paragraph(k, body_style),
                Paragraph(prob_str, body_style),
                Paragraph(f"<b>{status_tag}</b>", body_style)
            ])
    else:
        prob_rows.append([
            Paragraph(pred_label, body_style),
            Paragraph(pred_prob, body_style),
            Paragraph("Primary Prediction", body_style)
        ])
        
    prob_table = Table(prob_rows, colWidths=[230, 150, 150])
    prob_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#E2E8F0')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
        ('PADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(prob_table)
    story.append(Spacer(1, 15))
    
    # Radiography & Grad-CAM Visualizations
    story.append(Paragraph("<b>Radiographic Imagery & Explainability Visualization</b>", title_style))
    story.append(Paragraph("<i>Left: Original input X-ray. Right: Grad-CAM neural attention overlay highlighting salient features.</i>", subhead_style))
    story.append(Spacer(1, 6))
    
    # Prepare images for embedding
    img_cells = []
    try:
        orig_stream = io.BytesIO(original_image_bytes)
        rl_orig = RLImage(orig_stream, width=200, height=200)
        img_cells.append(rl_orig)
    except Exception:
        img_cells.append(Paragraph("Image preview not available", body_style))
        
    if overlay_b64 and "," in overlay_b64:
        try:
            raw_b64 = overlay_b64.split(",")[1]
            overlay_stream = io.BytesIO(base64.b64decode(raw_b64))
            rl_overlay = RLImage(overlay_stream, width=200, height=200)
            img_cells.append(rl_overlay)
        except Exception:
            img_cells.append(Paragraph("Grad-CAM visualization not available", body_style))
    else:
        img_cells.append(Paragraph("No Grad-CAM available for this region", body_style))
        
    img_table = Table([[img_cells[0], img_cells[1]]], colWidths=[265, 265])
    img_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('PADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(img_table)
    story.append(Spacer(1, 15))
    
    # Full Legal & Ethical Disclaimer
    footer_text = (
        "<b>LEGAL & RESEARCH NOTICE:</b> MedScan AI is an open-source deep learning framework designed strictly "
        "for educational demonstrations, algorithmic research, and academic benchmarking. It has not been approved "
        "by the US FDA, CE, or any statutory medical authority. The model outputs represent statistical correlations "
        "in training datasets and must never guide therapeutic, surgical, or clinical decisions."
    )
    story.append(Paragraph(footer_text, ParagraphStyle('LegalNotice', parent=body_style, fontSize=7, leading=9, textColor=colors.HexColor('#64748B'))))
    
    doc.build(story)
    return buffer.getvalue()
