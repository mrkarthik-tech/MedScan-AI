# MedScan AI — Multi-Region X-Ray Research Platform

> **Tagline:** AI-assisted medical image analysis prototype for research and education.

---

## Medical Safety & Disclaimer

**This software is strictly an educational and research prototype.**
- It does **not** diagnose patients, prescribe medication, or replace qualified healthcare professionals.
- It is **not** clinically validated, FDA-cleared, or CE-marked.
- Every prediction includes mandatory research disclaimers: *"AI-generated research prediction. This result is not a medical diagnosis and must not be used as a substitute for evaluation by a qualified healthcare professional."*

---

## Key Features

1. **Multi-Region X-Ray Routing (`backend/ml/routing/model_router.py`):**
   - Classifies uploaded X-ray images by body region (`EfficientNet-B0`) and prompts manual confirmation when confidence is below `0.70`.
   - Routes `CHEST` images to a `DenseNet-121` thoracic classifier.
   - Routes musculoskeletal regions (`HAND`, `WRIST`, `ELBOW`, `SHOULDER`, `FOREARM`, `ARM`, `KNEE`, `LEG`, `ANKLE`, `FOOT`, `HIP`) to an `EfficientNet-B0` fracture/abnormality classifier.
   - Explicitly refuses unsupported regions (`SPINE`, `PELVIS`, `OTHER`) instead of running the wrong model.
2. **Image Quality Validation:** Checks file validity, resolution, corruption, and extreme under/overexposure before inference.
3. **Explainable AI (Grad-CAM):** Generates thermal activation overlays showing salient regions influencing the PyTorch prediction.
4. **PDF Research Report Export:** Builds downloadable summary reports with ReportLab.
5. **Full-Stack Web Platform:** FastAPI backend + PyTorch (`torchvision`) inference + SQLAlchemy (SQLite locally / PostgreSQL via Docker) + React 18 / TypeScript / Vite / Tailwind CSS frontend.

---

## Architecture

```text
React Frontend (Vite + TypeScript + Tailwind)
        │  (/api/v1 via Vite dev proxy or Nginx)
        ▼
FastAPI Backend Gateway
        │
Image Quality & Exposure Validation
        │
        ▼
Body Region Classifier (EfficientNet-B0, torchvision)
        │
        ▼
Dynamic Model Router
   ├── CHEST ───────────────► DenseNet-121 Thoracic Model
   ├── Upper/Lower Limb ────► EfficientNet-B0 Musculoskeletal Model
   └── SPINE / PELVIS / OTHER ► Explicit Unsupported Refusal
        │
        ▼
Grad-CAM Heatmap Overlay + SQLite/PostgreSQL Persistence + PDF Report
```

---

## Dataset Provenance & Honest Prototype Status

- The bundled dataset generators (`datasets/generate_benchmark_dataset.py` and `datasets/prepare_mura_and_splits.py`) produce **synthetic placeholder radiographs** (drawn programmatically with Pillow) matching a MURA/NIH-style folder and patient-isolated CSV split schema (`70% train / 15% val / 15% test`, zero patient overlap).
- **Real clinical datasets (e.g., Stanford MURA, NIH ChestX-ray14, OAI)** are **not** bundled and must be downloaded separately under their respective licenses before any real-world evaluation.
- Model backbones in `backend/ml/models/` are pure **PyTorch (`torchvision`)** (`EfficientNet-B0`, `DenseNet-121`, and `ResNet-50` fallback).
- Pre-trained `.pt` checkpoints are git-ignored to keep the repository lightweight; when missing, the API gracefully falls back to ImageNet-pretrained backbones for pipeline testing, or you can train local checkpoints with `train_all.py`.

### Recorded Synthetic Prototype Metrics (`docs/model_card.md`)
| Model | Architecture | Status | Synthetic Test Accuracy | Macro F1 |
|---|---|---|---:|---:|
| Body Region Classifier (`v1`) | `efficientnet_b0` | Implemented | 44.25% | 0.3886 |
| Musculoskeletal / Fracture (`v1`) | `efficientnet_b0` | Implemented | 69.77% | 0.6879 |
| Chest Pathology (`v1`) | `densenet121` | Implemented | 90.91% | 0.7333 |
| Knee Metadata Card (`v1`) | `efficientnet_b0` | Planned metadata only (no `.pt` checkpoint) | — | — |

---

## Quick Start

### Option 1: Docker Compose
```bash
docker compose up --build
```
- **Frontend UI:** http://localhost:3000 (Nginx proxies `/api/` and `/storage/` to the backend)
- **FastAPI API:** http://localhost:8000
- **Swagger Docs:** http://localhost:8000/docs

### Option 2: Local Python + React

**Backend**
```bash
pip install -r requirements.txt

# Optional: generate synthetic demo data & train local .pt checkpoints
python -m backend.ml.training.train_all

# Run FastAPI server
python -m uvicorn backend.main:app --reload --port 8000
```

**Frontend**
```bash
cd frontend
npm install
npm run dev
```
Open http://localhost:5173 in your browser.

---

## Testing & Build Verification

```bash
# Backend unit & integration tests
python -m pytest tests/test_backend_and_ml.py -v

# Frontend TypeScript check & production build
cd frontend && npm run build
```

---

## License

MIT License — for educational demonstration and scientific research only.
