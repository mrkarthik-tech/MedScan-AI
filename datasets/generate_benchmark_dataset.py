"""
MedScan AI - Synthetic & Benchmark Medical Radiography Dataset Generator
Generates a balanced multi-body-part X-ray dataset (1,000 - 1,200 images)
spanning all anatomical regions and diagnostic classes with train/val/test splits.
"""

import os
import random
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import json

BODY_REGIONS = [
    "CHEST",
    "HAND",
    "WRIST",
    "ELBOW",
    "SHOULDER",
    "FOREARM",
    "ARM",
    "KNEE",
    "LEG",
    "ANKLE",
    "FOOT",
    "HIP",
    "PELVIS",
    "SPINE",
    "OTHER"
]

CHEST_CONDITIONS = [
    "Normal",
    "Pneumonia",
    "Pleural Effusion",
    "Atelectasis",
    "Pneumothorax"
]

BONE_CONDITIONS = [
    "Normal",
    "Fracture",
    "Dislocation",
    "Degenerative Changes"
]

def create_base_xray_canvas(width=224, height=224, noise_level=12):
    """Generates standard radiographic tissue density background with quantum mottle noise."""
    base_lum = random.randint(18, 35)
    img_array = np.full((height, width), base_lum, dtype=np.uint8)
    noise = np.random.normal(0, noise_level, (height, width)).astype(np.int16)
    noisy_img = np.clip(img_array.astype(np.int16) + noise, 0, 255).astype(np.uint8)
    img = Image.fromarray(noisy_img, mode='L')
    return img

def render_chest_xray(condition="Normal", size=(224, 224)):
    """Draws realistic thoracic cage, lung fields, mediastinum, cardiac silhouette, and ribs."""
    img = create_base_xray_canvas(size[0], size[1], noise_level=8)
    draw = ImageDraw.Draw(img)
    w, h = size
    
    # Soft tissue contour
    draw.ellipse([w * 0.05, h * 0.05, w * 0.95, h * 0.95], fill=45)
    
    # Thoracic cage and mediastinum
    mediastinum_w = 0.35 if condition == "Atelectasis" else 0.22
    heart_w = 0.48 if condition == "Atelectasis" else 0.30
    
    # Lung fields (radiolucent -> darker in X-ray inverted space, higher air density)
    left_lung = [w * 0.12, h * 0.15, w * 0.44, h * 0.82]
    right_lung = [w * 0.56, h * 0.15, w * 0.88, h * 0.82]
    
    draw.ellipse(left_lung, fill=22)
    draw.ellipse(right_lung, fill=22)
    
    # Ribs
    for y_offset in range(int(h * 0.2), int(h * 0.8), int(h * 0.09)):
        draw.arc([w * 0.08, y_offset, w * 0.50, y_offset + int(h * 0.15)], start=180, end=360, fill=130, width=3)
        draw.arc([w * 0.50, y_offset, w * 0.92, y_offset + int(h * 0.15)], start=180, end=360, fill=130, width=3)
        
    # Spine column
    draw.rectangle([w * 0.46, h * 0.08, w * 0.54, h * 0.92], fill=165)
    
    # Cardiac silhouette (heart shadow)
    cardiac_box = [w * (0.50 - heart_w * 0.4), h * 0.42, w * (0.50 + heart_w * 0.6), h * 0.80]
    draw.ellipse(cardiac_box, fill=180)
    
    # Pathological features
    if condition == "Pneumonia":
        # Opacity / Consolidation patch in right lower lobe or left mid-zone
        patch_x = random.choice([w * 0.60, w * 0.25])
        patch_y = random.uniform(h * 0.45, h * 0.65)
        draw.ellipse([patch_x - 25, patch_y - 20, patch_x + 30, patch_y + 25], fill=175)
    elif condition == "Pleural Effusion":
        # Blunted costophrenic angle / meniscus opacity at lung base
        draw.polygon([(w * 0.12, h * 0.85), (w * 0.44, h * 0.85), (w * 0.40, h * 0.68), (w * 0.12, h * 0.76)], fill=195)
    elif condition == "Pneumothorax":
        # Hyperlucent lung periphery with visceral pleural line
        draw.rectangle([w * 0.10, h * 0.18, w * 0.22, h * 0.70], fill=10)
        draw.line([(w * 0.22, h * 0.18), (w * 0.22, h * 0.70)], fill=180, width=2)
        
    # Apply soft radiographic scatter blur
    img = img.filter(ImageFilter.GaussianBlur(radius=1.2))
    return img

def render_bone_xray(region="KNEE", condition="Normal", size=(224, 224)):
    """Draws realistic musculoskeletal bone cortical boundaries, trabecular texture, and fractures."""
    img = create_base_xray_canvas(size[0], size[1], noise_level=9)
    draw = ImageDraw.Draw(img)
    w, h = size
    
    # Soft tissue boundary
    draw.rectangle([w * 0.15, 0, w * 0.85, h], fill=50)
    
    if region in ["KNEE", "LEG"]:
        # Femur (distal) and Tibia/Fibula (proximal) with joint space
        # Femoral condyles
        draw.polygon([(w * 0.30, 0), (w * 0.70, 0), (w * 0.78, h * 0.45), (w * 0.58, h * 0.48), (w * 0.42, h * 0.48), (w * 0.22, h * 0.45)], fill=190)
        # Joint space gap at h * 0.48 to h * 0.54
        # Tibial plateau
        draw.polygon([(w * 0.24, h * 0.55), (w * 0.44, h * 0.52), (w * 0.56, h * 0.52), (w * 0.76, h * 0.55), (w * 0.70, h), (w * 0.30, h)], fill=185)
        # Fibula head
        draw.polygon([(w * 0.78, h * 0.58), (w * 0.88, h * 0.60), (w * 0.84, h), (w * 0.76, h)], fill=175)
        # Patella shadow
        draw.ellipse([w * 0.40, h * 0.35, w * 0.60, h * 0.55], fill=160)
        
        if condition == "Fracture":
            # Cortical disruption / radiolucent fracture line across distal femur or proximal tibia
            frac_y = random.choice([h * 0.28, h * 0.72])
            draw.line([(w * 0.28, frac_y - 8), (w * 0.72, frac_y + 10)], fill=20, width=3)
            # Cortical step-off
            draw.line([(w * 0.26, frac_y - 12), (w * 0.30, frac_y)], fill=240, width=2)
        elif condition == "Dislocation":
            # Lateral subluxation of joint space
            draw.polygon([(w * 0.38, h * 0.55), (w * 0.90, h * 0.55), (w * 0.84, h), (w * 0.44, h)], fill=185)
        elif condition == "Degenerative Changes":
            # Osteophytes & joint space narrowing
            draw.polygon([(w * 0.20, h * 0.48), (w * 0.26, h * 0.46), (w * 0.24, h * 0.52)], fill=220)
            draw.polygon([(w * 0.74, h * 0.48), (w * 0.80, h * 0.46), (w * 0.76, h * 0.52)], fill=220)

    elif region in ["HAND", "WRIST", "FOREARM", "ARM", "ELBOW", "SHOULDER"]:
        # Metacarpals / Phalanges / Radius & Ulna
        # Forearm bones
        draw.rectangle([w * 0.32, h * 0.50, w * 0.48, h], fill=180) # Radius
        draw.rectangle([w * 0.54, h * 0.52, w * 0.68, h], fill=175) # Ulna
        # Carpal bones cluster
        draw.ellipse([w * 0.30, h * 0.38, w * 0.70, h * 0.52], fill=190)
        # Metacarpals (5 rays)
        for i, fx in enumerate([0.22, 0.35, 0.48, 0.61, 0.74]):
            draw.rectangle([w * fx, h * 0.08, w * (fx + 0.08), h * 0.38], fill=175)
            
        if condition == "Fracture":
            # Colles or scaphoid / metacarpal fracture line
            frac_y = random.choice([h * 0.25, h * 0.60])
            draw.line([(w * 0.30, frac_y - 6), (w * 0.50, frac_y + 8)], fill=15, width=3)
        elif condition == "Dislocation":
            # Displaced carpal alignment
            draw.ellipse([w * 0.22, h * 0.35, w * 0.62, h * 0.49], fill=210)
            
    elif region in ["ANKLE", "FOOT"]:
        # Distal tibia, fibula, talus, calcaneus
        draw.rectangle([w * 0.34, 0, w * 0.58, h * 0.55], fill=185) # Tibia
        draw.rectangle([w * 0.64, 0, w * 0.74, h * 0.55], fill=175) # Fibula
        draw.polygon([(w * 0.28, h * 0.56), (w * 0.76, h * 0.56), (w * 0.82, h * 0.85), (w * 0.20, h * 0.85)], fill=195)
        if condition == "Fracture":
            draw.line([(w * 0.60, h * 0.45), (w * 0.78, h * 0.48)], fill=20, width=3)
            
    elif region in ["HIP", "PELVIS"]:
        # Pelvic brim, femoral head & neck
        draw.arc([w * 0.10, h * 0.10, w * 0.90, h * 0.80], start=0, end=180, fill=180, width=20)
        draw.ellipse([w * 0.25, h * 0.45, w * 0.45, h * 0.65], fill=190) # Femoral head
        draw.rectangle([w * 0.20, h * 0.62, w * 0.35, h], fill=180) # Femur shaft
        if condition == "Fracture":
            draw.line([(w * 0.22, h * 0.55), (w * 0.45, h * 0.58)], fill=20, width=3)

    elif region == "SPINE":
        # Vertebral bodies and intervertebral disc spaces
        for y_idx in range(5):
            y_top = int(h * (0.10 + y_idx * 0.16))
            draw.rectangle([w * 0.35, y_top, w * 0.65, y_top + int(h * 0.11)], fill=190)
            # Spinous process
            draw.polygon([(w * 0.65, y_top + 10), (w * 0.80, y_top + 18), (w * 0.65, y_top + 26)], fill=165)
            
    else: # OTHER
        # General non-standard artifact / extremity view
        draw.ellipse([w * 0.20, h * 0.20, w * 0.80, h * 0.80], fill=120)
        draw.line([(w * 0.10, w * 0.10), (w * 0.90, w * 0.90)], fill=160, width=8)

    img = img.filter(ImageFilter.GaussianBlur(radius=1.0))
    return img

def generate_full_dataset(base_dir="data", total_samples=1200):
    """Generates 1200 realistic medical X-ray images organized in body parts and train/val/test splits."""
    os.makedirs(base_dir, exist_ok=True)
    splits = ["train", "val", "test"]
    split_weights = [0.70, 0.15, 0.15]
    
    manifest = []
    
    samples_per_region = total_samples // len(BODY_REGIONS)
    
    print(f"Generating {total_samples} benchmark medical X-ray images across {len(BODY_REGIONS)} body regions...")
    
    image_counter = 1
    for region in BODY_REGIONS:
        region_dir = os.path.join(base_dir, region.lower())
        os.makedirs(region_dir, exist_ok=True)
        
        for _ in range(samples_per_region):
            # Select split
            split = random.choices(splits, weights=split_weights)[0]
            
            # Determine diagnostic condition
            if region == "CHEST":
                condition = random.choice(CHEST_CONDITIONS)
                img = render_chest_xray(condition)
            elif region in ["HAND", "WRIST", "ELBOW", "SHOULDER", "FOREARM", "ARM", "KNEE", "LEG", "ANKLE", "FOOT", "HIP", "PELVIS", "SPINE"]:
                condition = random.choice(BONE_CONDITIONS)
                img = render_bone_xray(region, condition)
            else:
                condition = "Unknown"
                img = render_bone_xray("OTHER", "Normal")
                
            filename = f"{region.lower()}_{condition.lower().replace(' ', '_')}_{image_counter:04d}.png"
            filepath = os.path.join(region_dir, filename)
            img.save(filepath, "PNG")
            
            manifest.append({
                "id": f"img_{image_counter:05d}",
                "filename": filename,
                "filepath": os.path.relpath(filepath, os.path.dirname(base_dir)).replace("\\", "/"),
                "body_region": region,
                "condition": condition,
                "split": split,
                "width": 224,
                "height": 224
            })
            image_counter += 1
            
    # Save dataset manifest
    manifest_path = os.path.join(base_dir, "manifest.json")
    with open(manifest_path, "w") as f:
        json.dump(manifest, f, indent=2)
        
    print(f"Dataset generated successfully! {len(manifest)} total images saved to {base_dir} with manifest.")
    return manifest

if __name__ == "__main__":
    target_data_dir = os.path.join(os.path.dirname(__file__), "..", "data")
    generate_full_dataset(target_data_dir, total_samples=1200)
