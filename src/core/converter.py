"""Advanced format converter with dynamic options and regression-based adjustments."""

from PIL import Image
import numpy as np
from typing import Dict, Any, List


class AdvancedConverter:
    """Smart converter with quality regression and format-specific optimizations."""

    def __init__(self):
        self.quality_regression = {
            'JPEG': lambda size: max(80, 100 - size / 100000),  # Dynamic quality based on size
            'WEBP': lambda size: min(95, 85 + size / 50000),
        }

    def convert(self, img: Image.Image, target_format: str, options: Dict[str, Any] = None) -> Image.Image:
        """Convert with smart defaults and options."""
        options = options or {}
        img = img.convert("RGB") if target_format in ['JPEG', 'BMP'] and img.mode == 'RGBA' else img

        # Dynamic quality
        if target_format in self.quality_regression and 'quality' not in options:
            size = img.width * img.height
            options['quality'] = int(self.quality_regression[target_format](size))

        # Save to bytes for format conversion
        from io import BytesIO
        buffer = BytesIO()
        img.save(buffer, format=target_format, **options)
        buffer.seek(0)
        return Image.open(buffer)

    def get_formats(self) -> List[str]:
        """Supported formats."""
        return ['PNG', 'JPEG', 'WEBP', 'BMP', 'TIFF', 'ICO']


converter = AdvancedConverter()
