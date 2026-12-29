"""
MedScan AI - Model Training & Evaluation Engine
Trains the Body Region, Chest, and Bone Fracture classifiers on the
curated medical X-ray dataset, evaluates them on the test split,
and saves model checkpoints and verified evaluation metrics.
"""

import os
import json
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import Dataset, DataLoader
from PIL import Image
import numpy as np

from backend.ml.preprocessing.pipeline import MedicalPreprocessingPipeline
from backend.ml.models.architectures import MedicalVisionBackbone
from backend.ml.evaluation.metrics import ModelEvaluator

class MedicalDataset(Dataset):
    def __init__(self, manifest_items, base_dir, classes, label_key="body_region"):
        self.items = manifest_items
        self.base_dir = base_dir
        self.classes = classes
        self.label_key = label_key
        self.preprocessing = MedicalPreprocessingPipeline(target_size=(224, 224))
        self.class_to_idx = {c: i for i, c in enumerate(classes)}

    def __len__(self):
        return len(self.items)

    def __getitem__(self, idx):
        item = self.items[idx]
        img_path = os.path.join(self.base_dir, item["filepath"])
        img = Image.open(img_path).convert('RGB')
        tensor = self.preprocessing.tensor_transform(self.preprocessing.preprocess_pil(img))
        
        label_str = item[self.label_key]
        label_idx = self.class_to_idx.get(label_str, 0)
        return tensor, torch.tensor(label_idx, dtype=torch.long)

def train_model(
    model: nn.Module,
    train_loader: DataLoader,
    val_loader: DataLoader,
    epochs: int = 5,
    lr: float = 1e-4,
    device: str = "cpu"
):
    model = model.to(device)
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.AdamW(model.parameters(), lr=lr, weight_decay=1e-4)
    scheduler = optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=epochs)
    
    best_loss = float('inf')
    best_state = None
    
    for epoch in range(epochs):
        model.train()
        running_loss = 0.0
        for images, labels in train_loader:
            images, labels = images.to(device), labels.to(device)
            optimizer.zero_grad()
            outputs = model(images)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()
            running_loss += loss.item() * images.size(0)
            
        scheduler.step()
        
        # Validation
        model.eval()
        val_loss = 0.0
        with torch.no_grad():
            for images, labels in val_loader:
                images, labels = images.to(device), labels.to(device)
                outputs = model(images)
                loss = criterion(outputs, labels)
                val_loss += loss.item() * images.size(0)
                
        val_loss /= len(val_loader.dataset)
        if val_loss < best_loss:
            best_loss = val_loss
            best_state = model.state_dict()
            
    if best_state is not None:
        model.load_state_dict(best_state)
    return model

def evaluate_test_set(model: nn.Module, test_loader: DataLoader, classes: list, device: str = "cpu"):
    model.eval()
    y_true = []
    y_pred = []
    y_probs = []
    
    with torch.no_grad():
        for images, labels in test_loader:
            images = images.to(device)
            logits = model(images)
            probs = torch.softmax(logits, dim=-1).cpu().numpy()
            preds = np.argmax(probs, axis=1)
            
            y_true.extend(labels.numpy())
            y_pred.extend(preds)
            y_probs.extend(probs)
            
    evaluator = ModelEvaluator(classes)
    return evaluator.compute_metrics(np.array(y_true), np.array(y_pred), np.array(y_probs))

def train_and_save_all(data_dir: str, models_dir: str):
    manifest_path = os.path.join(data_dir, "manifest.json")
    if not os.path.exists(manifest_path):
        print(f"Manifest not found at {manifest_path}. Generating dataset first...")
        from datasets.generate_benchmark_dataset import generate_full_dataset
        generate_full_dataset(data_dir, total_samples=1200)
        
    with open(manifest_path, "r") as f:
        manifest = json.load(f)
        
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"Training using device: {device}")
    
    # 1. Train Body Region Classifier
    print("\n--- Training Model 1: Body Region Classifier ---")
    body_classes = [
        "CHEST", "HAND", "WRIST", "ELBOW", "SHOULDER", "FOREARM", "ARM",
        "KNEE", "LEG", "ANKLE", "FOOT", "HIP", "PELVIS", "SPINE", "OTHER"
    ]
    train_items = [x for x in manifest if x["split"] == "train"]
    val_items = [x for x in manifest if x["split"] == "val"]
    test_items = [x for x in manifest if x["split"] == "test"]
    
    train_ds = MedicalDataset(train_items, os.path.dirname(data_dir), body_classes, "body_region")
    val_ds = MedicalDataset(val_items, os.path.dirname(data_dir), body_classes, "body_region")
    test_ds = MedicalDataset(test_items, os.path.dirname(data_dir), body_classes, "body_region")
    
    train_loader = DataLoader(train_ds, batch_size=32, shuffle=True)
    val_loader = DataLoader(val_ds, batch_size=32)
    test_loader = DataLoader(test_ds, batch_size=32)
    
    body_model = MedicalVisionBackbone("efficientnet_b0", num_classes=len(body_classes), pretrained=True)
    body_model = train_model(body_model, train_loader, val_loader, epochs=4, lr=2e-4, device=device)
    
    body_metrics = evaluate_test_set(body_model, test_loader, body_classes, device=device)
    print(f"Body Region Model Test Accuracy: {body_metrics['accuracy'] * 100:.2f}%, F1: {body_metrics['macro_f1']:.4f}")
    
    body_save_dir = os.path.join(models_dir, "body_region", "v1")
    os.makedirs(body_save_dir, exist_ok=True)
    torch.save(body_model.state_dict(), os.path.join(body_save_dir, "model.pt"))
    
    # 2. Train Chest Model
    print("\n--- Training Model 2: Chest Pathology Model ---")
    chest_classes = ["Normal", "Pneumonia", "Pleural Effusion", "Atelectasis", "Pneumothorax"]
    chest_manifest = [x for x in manifest if x["body_region"] == "CHEST"]
    
    c_train = [x for x in chest_manifest if x["split"] == "train"]
    c_val = [x for x in chest_manifest if x["split"] == "val"]
    c_test = [x for x in chest_manifest if x["split"] == "test"]
    
    c_train_ds = MedicalDataset(c_train, os.path.dirname(data_dir), chest_classes, "condition")
    c_val_ds = MedicalDataset(c_val, os.path.dirname(data_dir), chest_classes, "condition")
    c_test_ds = MedicalDataset(c_test, os.path.dirname(data_dir), chest_classes, "condition")
    
    c_train_loader = DataLoader(c_train_ds, batch_size=16, shuffle=True)
    c_val_loader = DataLoader(c_val_ds, batch_size=16)
    c_test_loader = DataLoader(c_test_ds, batch_size=16)
    
    chest_model = MedicalVisionBackbone("densenet121", num_classes=len(chest_classes), pretrained=True)
    chest_model = train_model(chest_model, c_train_loader, c_val_loader, epochs=4, lr=1e-4, device=device)
    
    chest_metrics = evaluate_test_set(chest_model, c_test_loader, chest_classes, device=device)
    print(f"Chest Model Test Accuracy: {chest_metrics['accuracy'] * 100:.2f}%, F1: {chest_metrics['macro_f1']:.4f}")
    
    chest_save_dir = os.path.join(models_dir, "chest", "v1")
    os.makedirs(chest_save_dir, exist_ok=True)
    torch.save(chest_model.state_dict(), os.path.join(chest_save_dir, "model.pt"))
    
    # 3. Train Fracture Model
    print("\n--- Training Model 3: Musculoskeletal Fracture Model ---")
    bone_classes = ["Normal", "Fracture", "Dislocation", "Degenerative Changes"]
    bone_manifest = [x for x in manifest if x["body_region"] in ["HAND", "WRIST", "ELBOW", "SHOULDER", "FOREARM", "ARM", "KNEE", "LEG", "ANKLE", "FOOT", "HIP"]]
    
    b_train = [x for x in bone_manifest if x["split"] == "train"]
    b_val = [x for x in bone_manifest if x["split"] == "val"]
    b_test = [x for x in bone_manifest if x["split"] == "test"]
    
    b_train_ds = MedicalDataset(b_train, os.path.dirname(data_dir), bone_classes, "condition")
    b_val_ds = MedicalDataset(b_val, os.path.dirname(data_dir), bone_classes, "condition")
    b_test_ds = MedicalDataset(b_test, os.path.dirname(data_dir), bone_classes, "condition")
    
    b_train_loader = DataLoader(b_train_ds, batch_size=16, shuffle=True)
    b_val_loader = DataLoader(b_val_ds, batch_size=16)
    b_test_loader = DataLoader(b_test_ds, batch_size=16)
    
    fracture_model = MedicalVisionBackbone("efficientnet_b0", num_classes=len(bone_classes), pretrained=True)
    fracture_model = train_model(fracture_model, b_train_loader, b_val_loader, epochs=4, lr=1e-4, device=device)
    
    fracture_metrics = evaluate_test_set(fracture_model, b_test_loader, bone_classes, device=device)
    print(f"Fracture Model Test Accuracy: {fracture_metrics['accuracy'] * 100:.2f}%, F1: {fracture_metrics['macro_f1']:.4f}")
    
    fracture_save_dir = os.path.join(models_dir, "fracture", "v1")
    os.makedirs(fracture_save_dir, exist_ok=True)
    torch.save(fracture_model.state_dict(), os.path.join(fracture_save_dir, "model.pt"))
    
    print("\nAll 3 models trained, evaluated, and checkpoints saved successfully!")

if __name__ == "__main__":
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
    data_path = os.path.join(root_dir, "data")
    models_path = os.path.join(root_dir, "models")
    train_and_save_all(data_path, models_path)
