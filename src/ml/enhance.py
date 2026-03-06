"""Image enhancement using ML and traditional image processing."""

from PIL import Image, ImageEnhance
import numpy as np
from typing import Optional
from .hyper_algorithms import HyperAlgorithms


class ImageEnhancer:
    """Enhance images using multiple techniques."""

    def __init__(self):
        self.hyper_alg = HyperAlgorithms()  # Integrate hyper algorithms

    @staticmethod
    def enhance(img: Image.Image, brightness: float = 1.1, contrast: float = 1.2, 
                saturation: float = 1.15, sharpness: float = 1.3) -> Image.Image:
        """Apply multiple enhancement filters to an image."""
        try:
            # Brightness
            enhancer = ImageEnhance.Brightness(img)
            img = enhancer.enhance(brightness)

            # Contrast
            enhancer = ImageEnhance.Contrast(img)
            img = enhancer.enhance(contrast)

            # Color (saturation)
            enhancer = ImageEnhance.Color(img)
            img = enhancer.enhance(saturation)

            # Sharpness
            enhancer = ImageEnhance.Sharpness(img)
            img = enhancer.enhance(sharpness)

            return img
        except Exception as e:
            print(f"Enhancement failed: {e}")
            return img

    def hyper_enhance(self, img: Image.Image) -> Image.Image:
        """Apply hyper-level enhancement with fractal, ultrasonic, and civilizational maths."""
        try:
            arr = np.array(img.convert('RGB'))
            enhanced_arr = self.hyper_alg.apply_hyper_enhancement(arr)
            return Image.fromarray(enhanced_arr, 'RGB').convert(img.mode)
        except Exception as e:
            print(f"Hyper enhancement failed: {e}")
            return img

    @staticmethod
    def auto_white_balance(img: Image.Image) -> Image.Image:
        """Automatic white balance."""
        try:
            arr = np.array(img.convert('RGB')).astype(float)
            avg_color = np.mean(arr, axis=(0, 1))
            white_ref = 255
            scaling = white_ref / avg_color
            arr = np.clip(arr * scaling, 0, 255).astype(np.uint8)
            return Image.fromarray(arr, 'RGB').convert(img.mode)
        except Exception as e:
            print(f"White balance failed: {e}")
            return img
    """Enhance images using multiple techniques."""

    @staticmethod
    def enhance(img: Image.Image, brightness: float = 1.1, contrast: float = 1.2, 
                saturation: float = 1.15, sharpness: float = 1.3) -> Image.Image:
        """Apply multiple enhancement filters to an image."""
        try:
            # Brightness
            enhancer = ImageEnhance.Brightness(img)
            img = enhancer.enhance(brightness)

            # Contrast
            enhancer = ImageEnhance.Contrast(img)
            img = enhancer.enhance(contrast)

            # Color (saturation)
            enhancer = ImageEnhance.Color(img)
            img = enhancer.enhance(saturation)

            # Sharpness
            enhancer = ImageEnhance.Sharpness(img)
            img = enhancer.enhance(sharpness)

            return img
        except Exception as e:
            print(f"Enhancement failed: {e}")
            return img

    @staticmethod
    def auto_white_balance(img: Image.Image) -> Image.Image:
        """Automatic white balance."""
        try:
            arr = np.array(img.convert('RGB')).astype(float)
            avg_color = np.mean(arr, axis=(0, 1))
            white_ref = 255
            scaling = white_ref / avg_color
            arr = np.clip(arr * scaling, 0, 255).astype(np.uint8)
            return Image.fromarray(arr, 'RGB').convert(img.mode)
        except Exception as e:
            print(f"White balance failed: {e}")
            return img

    @staticmethod
    def denoise(img: Image.Image) -> Image.Image:
        """Simple denoise using median filter."""
        try:
            return img.filter(Image.MEDIAN)
        except Exception as e:
            print(f"Denoise failed: {e}")
            return img


enhancer = ImageEnhancer()
