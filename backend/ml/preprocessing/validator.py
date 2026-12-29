"""
MedScan AI - Medical Image Quality & Integrity Validator
Performs deterministic pre-inference checks to reject corrupted, blurry,
blank, or extreme luminance images before reaching deep learning inference.
"""

from typing import Tuple, Dict, Any
import numpy as np
from PIL import Image
import cv2

class ImageQualityValidator:
    def __init__(
        self,
        min_width: int = 64,
        min_height: int = 64,
        max_filesize_bytes: int = 25 * 1024 * 1024, # 25 MB
        blur_laplacian_threshold: float = 1.5,
        min_mean_luminance: float = 2.0,
        max_mean_luminance: float = 253.0,
        min_std_dev: float = 1.5
    ):
        self.min_width = min_width
        self.min_height = min_height
        self.max_filesize_bytes = max_filesize_bytes
        self.blur_laplacian_threshold = blur_laplacian_threshold
        self.min_mean_luminance = min_mean_luminance
        self.max_mean_luminance = max_mean_luminance
        self.min_std_dev = min_std_dev

    def validate_image(self, pil_image: Image.Image) -> Tuple[bool, str, Dict[str, Any]]:
        """
        Validates whether a PIL Image meets medical analysis quality standards.
        Returns: (is_valid, rejection_reason, metrics_dict)
        """
        if pil_image is None:
            return False, "Image object is empty or could not be decoded.", {}

        width, height = pil_image.size
        metrics = {
            "dimensions": f"{width}x{height}",
            "width": width,
            "height": height,
            "mode": pil_image.mode
        }

        # 1. Dimension Check
        if width < self.min_width or height < self.min_height:
            return False, f"Image resolution too low ({width}x{height}). Minimum required is {self.min_width}x{self.min_height}.", metrics

        # Convert to Grayscale Numpy Array for radiological checks
        img_gray = pil_image.convert('L')
        np_arr = np.array(img_gray, dtype=np.uint8)

        mean_lum = float(np.mean(np_arr))
        std_lum = float(np.std(np_arr))
        metrics["mean_luminance"] = round(mean_lum, 2)
        metrics["std_luminance"] = round(std_lum, 2)

        # 2. Extreme Darkness / Blank Check
        if mean_lum < self.min_mean_luminance:
            return False, "Image is excessively underexposed or completely black.", metrics

        # 3. Extreme Brightness Check
        if mean_lum > self.max_mean_luminance:
            return False, "Image is excessively overexposed or completely white.", metrics

        # 4. Low Dynamic Range / Contrast Check
        if std_lum < self.min_std_dev:
            return False, "Image lacks sufficient radiological contrast.", metrics

        # 5. Blur / Focus Check (Variance of Laplacian)
        laplacian_var = float(cv2.Laplacian(np_arr, cv2.CV_64F).var())
        metrics["sharpness_score"] = round(laplacian_var, 2)

        if laplacian_var < self.blur_laplacian_threshold:
            return False, "Image is severely blurred or out of focus. Please provide a clear diagnostic X-ray.", metrics

        return True, "Image quality passed.", metrics
