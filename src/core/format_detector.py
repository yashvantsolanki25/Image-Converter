"""Universal format detector and loader for images from files and URLs."""

import io
from typing import Tuple, Optional
from PIL import Image
import requests
import os


class UniversalFormatDetector:
    """Detect and load images from various formats and sources."""

    SUPPORTED_FORMATS = {'PNG', 'JPEG', 'JPG', 'BMP', 'WEBP', 'TIFF', 'ICO', 'GIF', 'HEIC'}

    @classmethod
    def load_from_file(cls, path: str) -> Tuple[Optional[Image.Image], str]:
        """Load image from file path, detecting format automatically."""
        try:
            if not os.path.exists(path):
                return None, 'FILE_NOT_FOUND'
            
            img = Image.open(path)
            img.load()  # Force load to check validity
            fmt = img.format or cls._detect_by_extension(path)
            
            # Convert to RGB/RGBA if needed
            if img.mode in ('RGBA', 'RGB'):
                pass
            elif img.mode == 'P':
                img = img.convert('RGBA')
            else:
                img = img.convert('RGB')
            
            return img, fmt
        except Exception as e:
            print(f"Failed to load from file: {e}")
            return None, 'LOAD_ERROR'

    @classmethod
    def load_from_url(cls, url: str) -> Tuple[Optional[Image.Image], str]:
        """Load image from URL, detecting format automatically."""
        try:
            response = requests.get(url, timeout=10, stream=True)
            response.raise_for_status()
            
            img = Image.open(io.BytesIO(response.content))
            img.load()
            fmt = img.format or 'PNG'
            
            if img.mode in ('RGBA', 'RGB'):
                pass
            elif img.mode == 'P':
                img = img.convert('RGBA')
            else:
                img = img.convert('RGB')
            
            return img, fmt
        except Exception as e:
            print(f"Failed to load from URL: {e}")
            return None, 'URL_ERROR'

    @staticmethod
    def _detect_by_extension(path: str) -> str:
        """Detect format by file extension."""
        ext = os.path.splitext(path)[1].lower()
        ext_map = {
            '.png': 'PNG',
            '.jpg': 'JPEG',
            '.jpeg': 'JPEG',
            '.gif': 'GIF',
            '.bmp': 'BMP',
            '.webp': 'WEBP',
            '.tiff': 'TIFF',
            '.ico': 'ICO',
        }
        return ext_map.get(ext, 'PNG')

    @classmethod
    def detect_format(cls, image: Image.Image) -> str:
        """Detect the format of a PIL Image."""
        return image.format or 'PNG'
