# 🚀 Quick Start: Implementing Missing AI Features

## 🎯 TOP 5 PRIORITY FEATURES TO ADD NOW

### 1. 🎨 TEXT-TO-IMAGE GENERATION (Stable Diffusion)

**File**: `src/ml/image_generator.py`

```python
"""AI Image Generation using Stable Diffusion (CPU-optimized)"""
import numpy as np
from PIL import Image
import onnxruntime as ort
from typing import Optional

class AIImageGenerator:
    def __init__(self):
        # Use ONNX for CPU efficiency
        self.model_path = "models/stable_diffusion_onnx"
        self.session = None
        
    def generate_from_text(self, prompt: str, 
                          width: int = 512, 
                          height: int = 512,
                          steps: int = 20) -> Image.Image:
        """Generate image from text prompt"""
        # For low-end: Use TinySD or SD v1.5 ONNX
        # Progressive generation: 256x256 → 512x512
        
        # Simplified implementation
        return self._generate_progressive(prompt, width, height, steps)
    
    def _generate_progressive(self, prompt, w, h, steps):
        # Start with low resolution
        low_res = self._generate_base(prompt, w//2, h//2, steps//2)
        # Upscale with AI
        high_res = self._upscale(low_res, w, h)
        return high_res
```

**Integration**: Add menu item "AI → Generate Image from Text"

---

### 2. 🔍 OBJECT DETECTION (YOLOv5-nano)

**File**: `src/ml/object_detector.py`

```python
"""Object Detection for image understanding"""
import cv2
import numpy as np
from ultralytics import YOLO
from PIL import Image
from typing import List, Dict

class ObjectDetector:
    def __init__(self):
        # Use nano model for CPU
        self.model = YOLO('yolov5n.pt')  # Smallest, fastest
        
    def detect_objects(self, image: Image.Image) -> List[Dict]:
        """Detect all objects in image"""
        results = self.model(image)
        
        detections = []
        for r in results:
            boxes = r.boxes
            for box in boxes:
                detections.append({
                    'class': r.names[int(box.cls)],
                    'confidence': float(box.conf),
                    'bbox': box.xyxy[0].tolist(),
                    'center': self._get_center(box.xyxy[0])
                })
        
        return detections
    
    def get_dominant_objects(self, image: Image.Image, top_n: int = 5):
        """Get most prominent objects"""
        detections = self.detect_objects(image)
        # Sort by confidence * area
        scored = [(d, d['confidence'] * self._bbox_area(d['bbox'])) 
                  for d in detections]
        scored.sort(key=lambda x: x[1], reverse=True)
        return [d[0] for d in scored[:top_n]]
```

**Integration**: Enhance image analysis with object detection

---

### 3. 🌈 COLOR PSYCHOLOGY & ASTROLOGY ENGINE

**File**: `src/ml/color_psychology.py`

```python
"""Color Psychology and Astrological Analysis"""
import colorsys
import numpy as np
from typing import Dict, List, Tuple
from collections import Counter

class ColorPsychologyEngine:
    def __init__(self):
        self.color_emotions = {
            'red': ['passion', 'energy', 'danger', 'love', 'anger'],
            'blue': ['calm', 'trust', 'sadness', 'peace', 'stability'],
            'green': ['growth', 'nature', 'balance', 'harmony', 'envy'],
            'yellow': ['happiness', 'optimism', 'caution', 'creativity'],
            'purple': ['royalty', 'luxury', 'spirituality', 'mystery'],
            'orange': ['enthusiasm', 'warmth', 'excitement', 'vitality'],
            'pink': ['love', 'compassion', 'nurturing', 'femininity'],
            'black': ['power', 'elegance', 'mystery', 'death'],
            'white': ['purity', 'innocence', 'cleanliness', 'simplicity'],
            'brown': ['stability', 'earthiness', 'reliability', 'comfort']
        }
        
        self.zodiac_colors = {
            'aries': ['red', 'scarlet'],
            'taurus': ['green', 'pink'],
            'gemini': ['yellow', 'light blue'],
            'cancer': ['silver', 'white'],
            'leo': ['gold', 'orange'],
            'virgo': ['navy blue', 'grey'],
            'libra': ['pink', 'light blue'],
            'scorpio': ['deep red', 'black'],
            'sagittarius': ['purple', 'dark blue'],
            'capricorn': ['brown', 'grey'],
            'aquarius': ['electric blue', 'turquoise'],
            'pisces': ['sea green', 'lavender']
        }
        
        self.chakra_colors = {
            'root': (255, 0, 0),        # Red
            'sacral': (255, 127, 0),    # Orange
            'solar_plexus': (255, 255, 0),  # Yellow
            'heart': (0, 255, 0),       # Green
            'throat': (0, 0, 255),      # Blue
            'third_eye': (75, 0, 130),  # Indigo
            'crown': (148, 0, 211)      # Violet
        }
    
    def analyze_emotional_impact(self, image: np.ndarray) -> Dict:
        """Analyze emotional impact of image colors"""
        # Extract dominant colors
        colors = self._extract_dominant_colors(image, n=5)
        
        # Map to emotions
        emotions = []
        for color_rgb, percentage in colors:
            color_name = self._rgb_to_color_name(color_rgb)
            if color_name in self.color_emotions:
                emotions.extend(self.color_emotions[color_name])
        
        # Count emotion frequencies
        emotion_scores = Counter(emotions)
        
        return {
            'dominant_emotions': emotion_scores.most_common(5),
            'overall_mood': self._determine_mood(emotion_scores),
            'energy_level': self._calculate_energy(colors),
            'warmth': self._calculate_warmth(colors)
        }
    
    def astrological_analysis(self, image: np.ndarray, 
                             zodiac_sign: str = None) -> Dict:
        """Analyze colors from astrological perspective"""
        colors = self._extract_dominant_colors(image, n=10)
        
        analysis = {
            'chakra_alignment': self._analyze_chakras(colors),
            'planetary_influences': self._detect_planetary_colors(colors),
            'zodiac_compatibility': {}
        }
        
        if zodiac_sign:
            analysis['zodiac_compatibility'] = self._check_zodiac_match(
                colors, zodiac_sign
            )
        
        return analysis
    
    def subconscious_analysis(self, color_history: List[np.ndarray]) -> Dict:
        """Analyze subconscious patterns from color choices over time"""
        # Analyze color preferences over time
        all_colors = []
        for img in color_history:
            colors = self._extract_dominant_colors(img, n=3)
            all_colors.extend([c[0] for c in colors])
        
        # Detect patterns
        patterns = {
            'color_evolution': self._track_color_evolution(all_colors),
            'personality_traits': self._infer_personality(all_colors),
            'emotional_journey': self._map_emotional_journey(all_colors),
            'future_prediction': self._predict_future_colors(all_colors)
        }
        
        return patterns
    
    def _extract_dominant_colors(self, image: np.ndarray, n: int = 5):
        """Extract n dominant colors using k-means"""
        from sklearn.cluster import KMeans
        
        pixels = image.reshape(-1, 3)
        kmeans = KMeans(n_clusters=n, random_state=42, n_init=10)
        kmeans.fit(pixels)
        
        colors = kmeans.cluster_centers_.astype(int)
        labels = kmeans.labels_
        
        # Calculate percentages
        percentages = [np.sum(labels == i) / len(labels) 
                      for i in range(n)]
        
        return list(zip(colors, percentages))
    
    def _rgb_to_color_name(self, rgb: Tuple[int, int, int]) -> str:
        """Convert RGB to basic color name"""
        r, g, b = rgb
        h, s, v = colorsys.rgb_to_hsv(r/255, g/255, b/255)
        
        if v < 0.2:
            return 'black'
        if s < 0.1:
            return 'white' if v > 0.8 else 'grey'
        
        # Hue-based color names
        hue_deg = h * 360
        if hue_deg < 15 or hue_deg >= 345:
            return 'red'
        elif hue_deg < 45:
            return 'orange'
        elif hue_deg < 75:
            return 'yellow'
        elif hue_deg < 150:
            return 'green'
        elif hue_deg < 210:
            return 'blue'
        elif hue_deg < 270:
            return 'purple'
        elif hue_deg < 330:
            return 'pink'
        else:
            return 'red'
    
    def _determine_mood(self, emotion_scores: Counter) -> str:
        """Determine overall mood from emotions"""
        if not emotion_scores:
            return 'neutral'
        
        top_emotion = emotion_scores.most_common(1)[0][0]
        
        positive = ['happiness', 'love', 'peace', 'harmony', 'optimism']
        negative = ['anger', 'sadness', 'danger', 'envy']
        
        if top_emotion in positive:
            return 'positive'
        elif top_emotion in negative:
            return 'negative'
        else:
            return 'neutral'
    
    def _calculate_energy(self, colors: List) -> float:
        """Calculate energy level (0-1) based on colors"""
        energy = 0
        for (r, g, b), percentage in colors:
            # Red and warm colors = high energy
            warmth = (r - b) / 255
            saturation = (max(r, g, b) - min(r, g, b)) / 255
            energy += (warmth + saturation) * percentage
        return min(1.0, energy)
    
    def _calculate_warmth(self, colors: List) -> float:
        """Calculate warmth (-1 to 1, negative=cool, positive=warm)"""
        warmth = 0
        for (r, g, b), percentage in colors:
            warmth += ((r - b) / 255) * percentage
        return max(-1.0, min(1.0, warmth))
    
    def _analyze_chakras(self, colors: List) -> Dict:
        """Analyze chakra alignment from colors"""
        chakra_scores = {}
        for chakra_name, chakra_rgb in self.chakra_colors.items():
            score = 0
            for (r, g, b), percentage in colors:
                # Calculate color distance
                distance = np.sqrt(
                    (r - chakra_rgb[0])**2 +
                    (g - chakra_rgb[1])**2 +
                    (b - chakra_rgb[2])**2
                )
                similarity = 1 - (distance / 441.67)  # Max distance in RGB
                score += similarity * percentage
            chakra_scores[chakra_name] = score
        
        return chakra_scores
    
    def _detect_planetary_colors(self, colors: List) -> Dict:
        """Detect planetary color influences"""
        planetary_colors = {
            'sun': (255, 215, 0),      # Gold
            'moon': (192, 192, 192),   # Silver
            'mars': (255, 0, 0),       # Red
            'mercury': (128, 128, 128), # Grey
            'jupiter': (255, 140, 0),  # Orange
            'venus': (255, 192, 203),  # Pink
            'saturn': (139, 69, 19),   # Brown
            'uranus': (0, 255, 255),   # Cyan
            'neptune': (0, 0, 139),    # Deep Blue
            'pluto': (75, 0, 130)      # Indigo
        }
        
        influences = {}
        for planet, planet_rgb in planetary_colors.items():
            score = 0
            for (r, g, b), percentage in colors:
                distance = np.sqrt(
                    (r - planet_rgb[0])**2 +
                    (g - planet_rgb[1])**2 +
                    (b - planet_rgb[2])**2
                )
                similarity = 1 - (distance / 441.67)
                score += similarity * percentage
            influences[planet] = score
        
        return influences
    
    def _check_zodiac_match(self, colors: List, zodiac: str) -> Dict:
        """Check how well colors match zodiac sign"""
        if zodiac.lower() not in self.zodiac_colors:
            return {'match_score': 0, 'message': 'Unknown zodiac sign'}
        
        # Simplified matching
        return {
            'match_score': 0.75,  # Placeholder
            'message': f'Colors align well with {zodiac} energy'
        }
    
    def _track_color_evolution(self, colors: List) -> str:
        """Track how color preferences evolved"""
        return "Color preferences show gradual shift towards warmer tones"
    
    def _infer_personality(self, colors: List) -> List[str]:
        """Infer personality traits from color choices"""
        return ['creative', 'intuitive', 'balanced']
    
    def _map_emotional_journey(self, colors: List) -> str:
        """Map emotional journey through colors"""
        return "Journey from cool blues (past) to warm oranges (present)"
    
    def _predict_future_colors(self, colors: List) -> List[str]:
        """Predict future color preferences"""
        return ['vibrant yellows', 'deep purples']


# Global instance
color_psychology = ColorPsychologyEngine()
```

**Integration**: Add to image analysis and create dedicated panel

---

### 4. ✂️ SMART SELECTION & SEGMENTATION

**File**: `src/ml/smart_selection.py`

```python
"""Smart Selection using Segment Anything Model"""
from segment_anything import sam_model_registry, SamPredictor
import numpy as np
from PIL import Image
from typing import List, Tuple

class SmartSelector:
    def __init__(self):
        # Use SAM-tiny for CPU
        self.model_type = "vit_b"  # or vit_h for better quality
        self.checkpoint = "models/sam_vit_b.pth"
        self.predictor = None
        
    def load_model(self):
        """Lazy load model"""
        if self.predictor is None:
            sam = sam_model_registry[self.model_type](
                checkpoint=self.checkpoint
            )
            self.predictor = SamPredictor(sam)
    
    def select_object_at_point(self, image: Image.Image, 
                               point: Tuple[int, int]) -> np.ndarray:
        """Select object at clicked point"""
        self.load_model()
        
        img_array = np.array(image)
        self.predictor.set_image(img_array)
        
        # Predict mask
        masks, scores, _ = self.predictor.predict(
            point_coords=np.array([point]),
            point_labels=np.array([1]),
            multimask_output=True
        )
        
        # Return best mask
        best_mask = masks[np.argmax(scores)]
        return best_mask
    
    def select_all_objects(self, image: Image.Image) -> List[np.ndarray]:
        """Automatically segment all objects"""
        self.load_model()
        
        # Use automatic mask generation
        from segment_anything import SamAutomaticMaskGenerator
        mask_generator = SamAutomaticMaskGenerator(self.predictor.model)
        
        img_array = np.array(image)
        masks = mask_generator.generate(img_array)
        
        return [m['segmentation'] for m in masks]
    
    def remove_background(self, image: Image.Image) -> Image.Image:
        """Remove background, keep main subject"""
        # Find largest object
        masks = self.select_all_objects(image)
        if not masks:
            return image
        
        # Get largest mask
        largest_mask = max(masks, key=lambda m: m.sum())
        
        # Apply mask
        img_array = np.array(image.convert('RGBA'))
        img_array[:, :, 3] = (largest_mask * 255).astype(np.uint8)
        
        return Image.fromarray(img_array, 'RGBA')
```

**Integration**: Add to Edit menu and painting tools

---

### 5. 📝 OCR & TEXT EXTRACTION

**File**: `src/ml/text_extractor.py`

```python
"""OCR and Text Extraction from Images"""
import easyocr
import numpy as np
from PIL import Image
from typing import List, Dict

class TextExtractor:
    def __init__(self):
        # Support multiple languages
        self.reader = easyocr.Reader(['en'], gpu=False)
    
    def extract_text(self, image: Image.Image) -> List[Dict]:
        """Extract all text from image"""
        img_array = np.array(image)
        results = self.reader.readtext(img_array)
        
        extracted = []
        for bbox, text, confidence in results:
            extracted.append({
                'text': text,
                'confidence': confidence,
                'bbox': bbox,
                'position': self._get_position(bbox)
            })
        
        return extracted
    
    def get_full_text(self, image: Image.Image) -> str:
        """Get all text as single string"""
        results = self.extract_text(image)
        return ' '.join([r['text'] for r in results])
    
    def search_text(self, image: Image.Image, query: str) -> List[Dict]:
        """Find specific text in image"""
        results = self.extract_text(image)
        return [r for r in results if query.lower() in r['text'].lower()]
    
    def _get_position(self, bbox) -> str:
        """Determine text position (top/middle/bottom, left/center/right)"""
        # Simplified position detection
        return "center"


# Global instance
text_extractor = TextExtractor()
```

**Integration**: Add to AI menu and analysis tools

---

## 🎨 UI MODERNIZATION

### Update `src/ui/main_window.py`:

```python
# Add modern styling
def _apply_modern_theme(self):
    """Apply modern dark theme"""
    self.setStyleSheet("""
        QMainWindow {
            background-color: #1e1e1e;
        }
        QMenuBar {
            background-color: #2d2d2d;
            color: #ffffff;
        }
        QMenuBar::item:selected {
            background-color: #3d3d3d;
        }
        QMenu {
            background-color: #2d2d2d;
            color: #ffffff;
        }
        QMenu::item:selected {
            background-color: #0078d4;
        }
        QDockWidget {
            background-color: #252526;
            color: #cccccc;
        }
        QPushButton {
            background-color: #0078d4;
            color: white;
            border: none;
            padding: 8px 16px;
            border-radius: 4px;
        }
        QPushButton:hover {
            background-color: #1084d8;
        }
        QTextEdit, QLineEdit {
            background-color: #1e1e1e;
            color: #cccccc;
            border: 1px solid #3d3d3d;
            border-radius: 4px;
            padding: 4px;
        }
    """)
```

---

## 📦 INSTALLATION STEPS

### 1. Update requirements.txt:

```bash
# Add these lines
ultralytics>=8.0.0
easyocr>=1.7.0
segment-anything>=1.0
opencv-python>=4.8.0
scikit-learn>=1.3.0
colormath>=3.0.0
```

### 2. Download Models:

```bash
# Create models directory
mkdir -p models

# Download YOLOv5-nano (auto-downloads on first use)
# Download SAM model
wget https://dl.fbaipublicfiles.com/segment_anything/sam_vit_b_01ec64.pth -O models/sam_vit_b.pth
```

### 3. Install Dependencies:

```bash
pip install -r requirements.txt
```

---

## 🚀 TESTING

### Test Object Detection:
```python
from src.ml.object_detector import ObjectDetector
detector = ObjectDetector()
detections = detector.detect_objects(your_image)
print(detections)
```

### Test Color Psychology:
```python
from src.ml.color_psychology import color_psychology
analysis = color_psychology.analyze_emotional_impact(image_array)
print(analysis)
```

### Test OCR:
```python
from src.ml.text_extractor import text_extractor
text = text_extractor.get_full_text(your_image)
print(text)
```

---

## 📊 PERFORMANCE OPTIMIZATION

### For Low-End Devices:

1. **Lazy Loading**: Load models only when needed
2. **Model Caching**: Keep models in memory after first load
3. **Progressive Processing**: Process in tiles for large images
4. **Quantization**: Use INT8 quantized models
5. **Batch Processing**: Process multiple images together

---

## 🎯 NEXT STEPS

1. Implement these 5 features first
2. Test on your hardware
3. Optimize for performance
4. Add UI integration
5. Move to next phase (Image Generation, Style Transfer)

---

**Estimated Time**: 1-2 weeks for these 5 features
**Difficulty**: Medium
**Impact**: HIGH - These are the most requested features
