# MedScan AI Architecture

MedScan AI employs a modular deep-learning pipeline designed for multi-body-part X-ray analysis.

## Core Pipeline

```
X-ray Upload ➔ Image Validation ➔ Body Region Classifier ➔ Model Router
                                                                │
           ┌───────────────────────────┬────────────────────────┘
           ▼                           ▼
  Chest Pathology Model      MURA Musculoskeletal Model      Unsupported Region
 (DenseNet121 / EffNet)       (ResNet50 / EffNet)           ("Model Unavailable")
           │                           │
           └───────────────────────────┼────────────────────────┐
                                       ▼                        ▼
                               Grad-CAM Visualizer       Database Persistence
```

## Key Engineering Principles
1. **No False Substitution**: Knee or Spine X-rays are never routed to a Wrist model.
2. **Quality Gatekeeper**: Corrupt, dark (<5 mean luminance), or low resolution (<128x128) images are rejected before inference.
3. **Medical Safety**: Inescapable research disclaimers on all outputs and exported reports.
