# MedScan AI Model Card

## Model Overview
- **Models:** Body Region Classifier (`efficientnet_b0`), Chest Pathology (`densenet121`), Musculoskeletal/Fracture (`efficientnet_b0`).
- **Input Resolution:** 224×224 RGB (grayscale radiographs expanded to 3 channels).
- **Framework:** PyTorch (`torchvision`) with Grad-CAM explainability.

## Data Provenance Notice
The included generator scripts (`datasets/generate_benchmark_dataset.py` and `datasets/prepare_mura_and_splits.py`) create **synthetic placeholder radiographs** for end-to-end pipeline verification and patient-isolated split testing. They are **not** real clinical hospital scans.

## Intended Use
- Educational demonstration and prototyping of multi-region medical imaging pipelines, model routing, and Grad-CAM visualization.

## Out-of-Scope Use
- Clinical diagnosis, surgical planning, patient triage, or therapeutic decision-making.

## Recorded Prototype Metrics (Synthetic Test Split)
- **Body Region Classifier (`v1`):** Accuracy 44.25%, Macro F1 0.3886 (prompts manual confirmation when confidence < 0.70)
- **Musculoskeletal / Fracture Model (`v1`):** Accuracy 69.77%, Macro F1 0.6879, ROC-AUC 0.865
- **Chest Pathology Model (`v1`):** Accuracy 90.91%, Macro F1 0.7333, ROC-AUC 0.945
- **Knee Metadata Card (`v1`):** Planned specification only — no trained checkpoint is currently included.
