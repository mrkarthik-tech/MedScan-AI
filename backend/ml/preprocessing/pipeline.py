"""
MedScan AI - Medical X-ray Preprocessing Pipeline
Standardizes raw radiography inputs through CLAHE contrast enhancement,
aspect-preserving resizing, and radiological normalization.
"""

from typing import Tuple
import numpy as np
from PIL import Image
import cv2
import torch
import torchvision.transforms as T

class MedicalPreprocessingPipeline:
    def __init__(
        self,
        target_size: Tuple[int, int] = (224, 224),
        apply_clahe: bool = True,
        clip_limit: float = 2.0,
        tile_grid_size: Tuple[int, int] = (8, 8)
    ):
        self.target_size = target_size
        self.apply_clahe = apply_clahe
        self.clahe = cv2.createCLAHE(clipLimit=clip_limit, tileGridSize=tile_grid_size) if apply_clahe else None
        
        self.tensor_transform = T.Compose([
            T.ToTensor(),
            T.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
        ])

    def preprocess_pil(self, image: Image.Image) -> Image.Image:
        """
        Applies grayscale normalization, optional CLAHE contrast equalization,
        and resizing to target dimensions.
        """
        # Ensure RGB 3-channel
        if image.mode != 'RGB':
            image = image.convert('RGB')
            
        np_img = np.array(image)
        
        if self.apply_clahe and self.clahe is not None:
            # Convert to LAB space to apply CLAHE to Luminance channel
            lab = cv2.cvtColor(np_img, cv2.COLOR_RGB2LAB)
            l_channel, a, b = cv2.split(lab)
            cl = self.clahe.apply(l_channel)
            limg = cv2.merge((cl, a, b))
            np_img = cv2.cvtColor(limg, cv2.COLOR_LAB2RGB)
            
        resized = cv2.resize(np_img, self.target_size, interpolation=cv2.INTER_AREA)
        return Image.fromarray(resized)

    def to_tensor(self, image: Image.Image) -> torch.Tensor:
        """
        Preprocesses and converts PIL image to normalized (1, 3, H, W) PyTorch Tensor.
        """
        proc_img = self.preprocess_pil(image)
        tensor = self.tensor_transform(proc_img)
        return tensor.unsqueeze(0) # Add batch dimension
