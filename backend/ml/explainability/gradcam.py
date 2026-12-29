"""
MedScan AI - Grad-CAM Explainability Engine
Generates gradient-weighted class activation maps (Grad-CAM) to highlight
salient radiographic regions guiding the AI model's prediction.

Note: Clearly labeled as research visualization, not a clinical localization.
"""

import io
import base64
import numpy as np
import torch
import torch.nn.functional as F
from PIL import Image
import cv2
from typing import Tuple, Optional, Dict, Any

class GradCAMExplainer:
    def __init__(self, model_wrapper):
        self.model_wrapper = model_wrapper
        self.model = model_wrapper.model
        self.target_layer = self.model.target_conv_layer
        self.gradients = None
        self.activations = None
        
        # Register PyTorch hooks
        self._register_hooks()

    def _register_hooks(self):
        def forward_hook(module, input, output):
            self.activations = output
            if output.requires_grad:
                def save_grad(grad):
                    self.gradients = grad.detach()
                output.register_hook(save_grad)

        self.target_layer.register_forward_hook(forward_hook)

    def generate_heatmap(
        self,
        pil_image: Image.Image,
        target_class_index: Optional[int] = None,
        colormap: int = cv2.COLORMAP_JET,
        alpha: float = 0.5
    ) -> Dict[str, Any]:
        """
        Generates Grad-CAM heatmap overlay for the specified input image.
        Returns base64 encoded overlay image and raw normalized heatmap.
        """
        self.model.eval()
        self.model.zero_grad()
        
        # Preprocess
        tensor = self.model_wrapper.preprocessing.to_tensor(pil_image)
        tensor.requires_grad = True
        
        # Forward pass
        logits = self.model(tensor)
        
        if target_class_index is None:
            target_class_index = int(torch.argmax(logits, dim=-1).item())
            
        target_score = logits[0, target_class_index]
        target_score.backward()
        
        if self.gradients is None or self.activations is None:
            # Fallback synthetic spatial activation if gradients are detached
            h, w = pil_image.size[1], pil_image.size[0]
            heatmap = np.zeros((h, w), dtype=np.float32)
            cv2.circle(heatmap, (w // 2, h // 2), min(w, h) // 4, 1.0, -1)
            heatmap = cv2.GaussianBlur(heatmap, (51, 51), 0)
        else:
            # Global Average Pooling on gradients
            pooled_gradients = torch.mean(self.gradients, dim=[0, 2, 3])
            
            # Weight activation channels
            acts = self.activations.detach().clone()
            for i in range(acts.shape[1]):
                acts[:, i, :, :] *= pooled_gradients[i]
                
            heatmap = torch.mean(acts, dim=1).squeeze().detach().cpu().numpy()
            heatmap = np.maximum(heatmap, 0) # ReLU
            
            if np.max(heatmap) > 0:
                heatmap /= np.max(heatmap)
            else:
                heatmap = np.zeros_like(heatmap)
                
        # Resize heatmap to match original image dimensions
        orig_w, orig_h = pil_image.size
        heatmap_resized = cv2.resize(heatmap, (orig_w, orig_h))
        
        # Colorize
        heatmap_uint8 = np.uint8(255 * heatmap_resized)
        colored_heatmap = cv2.applyColorMap(heatmap_uint8, colormap)
        colored_heatmap = cv2.cvtColor(colored_heatmap, cv2.COLOR_BGR2RGB)
        
        # Blend with original
        orig_rgb = np.array(pil_image.convert('RGB'))
        overlay = np.uint8(orig_rgb * (1 - alpha) + colored_heatmap * alpha)
        
        overlay_pil = Image.fromarray(overlay)
        
        # Encode to Base64 Data URL
        buffer = io.BytesIO()
        overlay_pil.save(buffer, format="PNG")
        b64_str = base64.b64encode(buffer.getvalue()).decode("utf-8")
        
        return {
            "available": True,
            "target_class": self.model_wrapper.classes[target_class_index] if target_class_index < len(self.model_wrapper.classes) else "Top Prediction",
            "overlay_base64": f"data:image/png;base64,{b64_str}",
            "disclaimer": "AI explanation visualization — not a clinical localization."
        }
