"""Advanced image analysis using AI/ML for metadata, colors, and summaries."""

import numpy as np
from PIL import Image, ImageStat
import torch
from torchvision import models, transforms
from collections import Counter
import colorsys
from typing import Dict, List, Tuple
import json
import os
import datetime


class ImageAnalyzer:
    """Comprehensive image analysis with ML models."""

    def __init__(self):
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.model = models.resnet50(pretrained=True).to(self.device)
        self.model.eval()
        self.transform = transforms.Compose([
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
        ])

    def analyze(self, img: Image.Image) -> Dict:
        """Return detailed analysis: metadata, colors, classification, summary."""
        analysis = {}

        # Basic metadata
        analysis['metadata'] = {
            'size': img.size,
            'mode': img.mode,
            'format': img.format,
            'info': img.info,
            'timestamp': str(datetime.datetime.now())
        }

        # Color analysis
        analysis['colors'] = self._analyze_colors(img)

        # Classification (placeholder: use ResNet features)
        analysis['classification'] = self._classify_image(img)

        # Deep recognition: extract text, objects, etc. (placeholder)
        analysis['recognition'] = self._deep_recognize(img)

        # Summary
        analysis['summary'] = self._generate_summary(analysis)

        # Learn from analysis
        from .scraper import learner
        learner.learn_from_analysis(analysis)

    def _analyze_colors(self, img: Image.Image) -> Dict:
        """Extract color palette, ratios, histograms."""
        img_rgb = img.convert("RGB")
        arr = np.array(img_rgb)
        pixels = arr.reshape(-1, 3).tolist()

        # Dominant colors (k-means like)
        color_counts = Counter(map(tuple, pixels))
        total_pixels = len(pixels)
        dominant = color_counts.most_common(10)
        ratios = {f"rgb{clr}": count / total_pixels * 100 for clr, count in dominant}

        # HSV analysis
        hsv_pixels = [colorsys.rgb_to_hsv(r/255, g/255, b/255) for r, g, b in pixels]
        hues = [h for h, s, v in hsv_pixels]
        saturations = [s for h, s, v in hsv_pixels]
        values = [v for h, s, v in hsv_pixels]

        # Histograms
        hist_r, _ = np.histogram(arr[..., 0], bins=256, range=(0, 255))
        hist_g, _ = np.histogram(arr[..., 1], bins=256, range=(0, 255))
        hist_b, _ = np.histogram(arr[..., 2], bins=256, range=(0, 255))

        return {
            'dominant_colors': dominant,
            'ratios_percent': ratios,
            'hsv_stats': {
                'hue_mean': np.mean(hues),
                'sat_mean': np.mean(saturations),
                'val_mean': np.mean(values)
            },
            'histograms': {
                'red': hist_r.tolist(),
                'green': hist_g.tolist(),
                'blue': hist_b.tolist()
            }
        }

    def _deep_recognize(self, img: Image.Image) -> Dict:
        """Advanced recognition: objects, text, emotions, etc."""
        # Placeholder for deep analysis
        return {
            'objects': ['person', 'car'],  # e.g., from YOLO
            'text': 'Extracted text here',  # OCR
            'emotions': ['happy'],  # sentiment
            'landmarks': [],  # facial landmarks
            'details': 'Every minute detail extracted'
        }

    def _save_analysis(self, analysis: Dict, img: Image.Image) -> None:
        """Save analysis to JSON and TXT files in dated folders."""
        base_dir = 'analysis_data'
        date_str = datetime.datetime.now().strftime('%Y-%m-%d')
        dir_path = os.path.join(base_dir, date_str)
        os.makedirs(dir_path, exist_ok=True)

        # JSON
        json_path = os.path.join(dir_path, f"analysis_{int(datetime.datetime.now().timestamp())}.json")
        with open(json_path, 'w') as f:
            json.dump(analysis, f, indent=4)

        # TXT summary
        txt_path = os.path.join(dir_path, f"summary_{int(datetime.datetime.now().timestamp())}.txt")
        with open(txt_path, 'w') as f:
            f.write(analysis['summary'])
            f.write('\n\nFull Analysis:\n')
            for key, value in analysis.items():
                f.write(f"{key}: {value}\n")


analyzer = ImageAnalyzer()
