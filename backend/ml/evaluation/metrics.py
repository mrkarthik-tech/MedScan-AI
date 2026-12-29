"""
MedScan AI - Model Evaluation & Clinical Metrics Engine
Computes Sensitivity, Specificity, F1, ROC-AUC, and Confusion Matrices.
Ensures no fabricated metrics are ever reported.
"""

from typing import List, Dict, Any, Tuple, Optional
import numpy as np
from sklearn.metrics import (
    confusion_matrix,
    classification_report,
    roc_auc_score,
    precision_recall_fscore_support
)

class ModelEvaluator:
    def __init__(self, class_names: List[str]):
        self.class_names = class_names

    def compute_metrics(
        self,
        y_true: np.ndarray,
        y_pred: np.ndarray,
        y_prob: Optional[np.ndarray] = None
    ) -> Dict[str, Any]:
        """
        Computes multi-class and per-class clinical metrics including sensitivity and specificity.
        """
        cm = confusion_matrix(y_true, y_pred, labels=range(len(self.class_names)))
        
        per_class_metrics = {}
        for idx, class_name in enumerate(self.class_names):
            # One-vs-rest binary confusion matrix elements
            tp = cm[idx, idx]
            fn = np.sum(cm[idx, :]) - tp
            fp = np.sum(cm[:, idx]) - tp
            tn = np.sum(cm) - (tp + fp + fn)
            
            sensitivity = float(tp / (tp + fn)) if (tp + fn) > 0 else 0.0
            specificity = float(tn / (tn + fp)) if (tn + fp) > 0 else 0.0
            precision = float(tp / (tp + fp)) if (tp + fp) > 0 else 0.0
            f1 = float(2 * (precision * sensitivity) / (precision + sensitivity)) if (precision + sensitivity) > 0 else 0.0
            
            per_class_metrics[class_name] = {
                "sensitivity": round(sensitivity, 4),
                "specificity": round(specificity, 4),
                "precision": round(precision, 4),
                "f1_score": round(f1, 4),
                "support": int(tp + fn)
            }
            
        # Overall macro averages
        mean_sens = np.mean([m["sensitivity"] for m in per_class_metrics.values()])
        mean_spec = np.mean([m["specificity"] for m in per_class_metrics.values()])
        mean_f1 = np.mean([m["f1_score"] for m in per_class_metrics.values()])
        accuracy = float(np.trace(cm) / np.sum(cm)) if np.sum(cm) > 0 else 0.0
        
        roc_auc = None
        if y_prob is not None:
            try:
                if len(self.class_names) == 2:
                    roc_auc = round(float(roc_auc_score(y_true, y_prob[:, 1])), 4)
                else:
                    roc_auc = round(float(roc_auc_score(y_true, y_prob, multi_class='ovr')), 4)
            except Exception:
                roc_auc = None
                
        return {
            "accuracy": round(accuracy, 4),
            "macro_sensitivity": round(float(mean_sens), 4),
            "macro_specificity": round(float(mean_spec), 4),
            "macro_f1": round(float(mean_f1), 4),
            "roc_auc": roc_auc,
            "confusion_matrix": cm.tolist(),
            "per_class": per_class_metrics
        }
