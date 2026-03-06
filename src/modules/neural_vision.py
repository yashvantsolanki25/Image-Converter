"""
NEURAL VISION ENGINE MODULE
Advanced image understanding with real-time processing
Self-contained, production-ready module
"""

import numpy as np
from PIL import Image
from typing import Dict, List, Tuple, Optional
import colorsys
import time


class NeuralVisionEngine:
    """
    Neural vision system for deep image understanding
    
    Features:
    - Real-time color analysis
    - Pattern recognition
    - Emotion detection from visuals
    - Semantic understanding
    - Multi-scale analysis
    """
    
    def __init__(self):
        self.color_emotions = self._build_color_emotion_map()
        self.pattern_cache = {}
        self.stats = {
            'images_analyzed': 0,
            'avg_analysis_time': 0
        }
    
    def analyze(self, image: Image.Image, x: int = None, y: int = None) -> Dict:
        """
        Comprehensive image analysis
        
        Args:
            image: PIL Image
            x, y: Optional point coordinates for focused analysis
            
        Returns:
            Complete analysis dictionary
        """
        start_time = time.time()
        
        # Full image or point analysis
        if x is not None and y is not None:
            result = self._analyze_point(image, x, y)
        else:
            result = self._analyze_full(image)
        
        # Update stats
        analysis_time = time.time() - start_time
        self.stats['images_analyzed'] += 1
        self.stats['avg_analysis_time'] = (
            (self.stats['avg_analysis_time'] * (self.stats['images_analyzed'] - 1) + analysis_time)
            / self.stats['images_analyzed']
        )
        
        result['analysis_time'] = analysis_time
        
        return result
    
    def _analyze_point(self, image: Image.Image, x: int, y: int) -> Dict:
        """Analyze specific point in image"""
        # Get pixel color
        pixel = image.getpixel((x, y))
        if isinstance(pixel, int):
            pixel = (pixel, pixel, pixel)
        
        r, g, b = pixel[:3]
        h, s, v = colorsys.rgb_to_hsv(r/255, g/255, b/255)
        
        # Get context around point
        context = self._get_context(image, x, y, radius=20)
        
        return {
            'type': 'point',
            'position': (x, y),
            'color': {
                'rgb': (r, g, b),
                'hsv': (h*360, s*100, v*100),
                'name': self._color_name(h*360),
                'hex': f'#{r:02x}{g:02x}{b:02x}'
            },
            'emotion': self._detect_emotion(h*360, s*100, v*100),
            'context': {
                'variance': float(np.var(context)),
                'mean_brightness': float(np.mean(context)),
                'texture': self._analyze_texture(context),
                'pattern': self._detect_pattern(context)
            },
            'semantic': self._semantic_understanding(r, g, b, context)
        }
    
    def _analyze_full(self, image: Image.Image) -> Dict:
        """Analyze entire image"""
        # Convert to array
        img_array = np.array(image)
        
        # Color analysis
        colors = self._extract_dominant_colors(img_array, n=5)
        
        # Overall statistics
        mean_color = img_array.mean(axis=(0, 1))
        std_color = img_array.std(axis=(0, 1))
        
        # Detect overall emotion
        h, s, v = colorsys.rgb_to_hsv(
            mean_color[0]/255, mean_color[1]/255, mean_color[2]/255
        )
        
        # Composition analysis
        composition = self._analyze_composition(img_array)
        
        return {
            'type': 'full',
            'dimensions': (image.width, image.height),
            'dominant_colors': colors,
            'statistics': {
                'mean_rgb': mean_color.tolist(),
                'std_rgb': std_color.tolist(),
                'brightness': float(np.mean(img_array)),
                'contrast': float(np.std(img_array))
            },
            'emotion': self._detect_emotion(h*360, s*100, v*100),
            'composition': composition,
            'semantic': self._semantic_full(img_array, colors)
        }
    
    def _get_context(self, image: Image.Image, x: int, y: int, radius: int) -> np.ndarray:
        """Get surrounding context"""
        x1 = max(0, x - radius)
        y1 = max(0, y - radius)
        x2 = min(image.width, x + radius)
        y2 = min(image.height, y + radius)
        
        region = image.crop((x1, y1, x2, y2))
        return np.array(region)
    
    def _color_name(self, hue: float) -> str:
        """Convert hue to color name"""
        if hue < 15 or hue >= 345:
            return 'red'
        elif hue < 45:
            return 'orange'
        elif hue < 75:
            return 'yellow'
        elif hue < 150:
            return 'green'
        elif hue < 210:
            return 'cyan'
        elif hue < 255:
            return 'blue'
        elif hue < 285:
            return 'purple'
        elif hue < 315:
            return 'magenta'
        else:
            return 'pink'
    
    def _detect_emotion(self, h: float, s: float, v: float) -> Dict:
        """Detect emotion from color"""
        color_name = self._color_name(h)
        base_emotions = self.color_emotions.get(color_name, ['neutral'])
        
        # Intensity from saturation and value
        intensity = (s * v) / 10000
        
        # Valence (positive/negative)
        if h < 60 or h > 300:
            valence = 0.5  # Warm = positive
        elif 150 < h < 270:
            valence = -0.3  # Cool = negative
        else:
            valence = 0.0
        
        valence += (v - 50) / 100  # Brightness affects valence
        
        return {
            'primary': base_emotions[0],
            'secondary': base_emotions[1:],
            'intensity': intensity,
            'valence': np.clip(valence, -1, 1),
            'arousal': intensity
        }
    
    def _analyze_texture(self, context: np.ndarray) -> str:
        """Analyze texture"""
        if context.ndim == 3:
            gray = context.mean(axis=2)
        else:
            gray = context
        
        variance = np.var(gray)
        
        if variance < 100:
            return 'smooth'
        elif variance < 500:
            return 'moderate'
        elif variance < 1500:
            return 'rough'
        else:
            return 'very_rough'
    
    def _detect_pattern(self, context: np.ndarray) -> str:
        """Detect visual pattern"""
        if context.ndim == 3:
            gray = context.mean(axis=2)
        else:
            gray = context
        
        # Directional variance
        h_var = np.var(gray, axis=0).mean()
        v_var = np.var(gray, axis=1).mean()
        
        if h_var > v_var * 2:
            return 'horizontal_lines'
        elif v_var > h_var * 2:
            return 'vertical_lines'
        elif h_var > 100 and v_var > 100:
            return 'complex'
        else:
            return 'uniform'
    
    def _semantic_understanding(self, r: int, g: int, b: int, context: np.ndarray) -> Dict:
        """Semantic understanding of visual content"""
        # Determine likely content type
        brightness = (r + g + b) / 3
        
        content_type = 'unknown'
        if brightness > 200:
            content_type = 'bright_area'
        elif brightness < 50:
            content_type = 'dark_area'
        else:
            content_type = 'mid_tone'
        
        # Analyze context complexity
        complexity = np.std(context)
        
        return {
            'content_type': content_type,
            'complexity': 'high' if complexity > 50 else 'low',
            'likely_subject': self._infer_subject(r, g, b, complexity)
        }
    
    def _infer_subject(self, r: int, g: int, b: int, complexity: float) -> str:
        """Infer likely subject"""
        if g > r and g > b and complexity > 30:
            return 'nature/vegetation'
        elif b > r and b > g:
            return 'sky/water'
        elif r > g and r > b:
            return 'warm_object'
        elif complexity < 20:
            return 'solid_surface'
        else:
            return 'complex_scene'
    
    def _extract_dominant_colors(self, img_array: np.ndarray, n: int = 5) -> List[Dict]:
        """Extract dominant colors using simple clustering"""
        # Reshape to list of pixels
        pixels = img_array.reshape(-1, 3)
        
        # Sample for performance
        if len(pixels) > 10000:
            indices = np.random.choice(len(pixels), 10000, replace=False)
            pixels = pixels[indices]
        
        # Simple k-means-like clustering
        colors = []
        for _ in range(n):
            if len(pixels) == 0:
                break
            
            # Pick random center
            center = pixels[np.random.randint(len(pixels))]
            
            # Find close pixels
            distances = np.linalg.norm(pixels - center, axis=1)
            close = distances < 50
            
            if close.sum() > 0:
                # Average of close pixels
                color = pixels[close].mean(axis=0).astype(int)
                colors.append({
                    'rgb': tuple(color),
                    'hex': f'#{color[0]:02x}{color[1]:02x}{color[2]:02x}',
                    'percentage': float(close.sum() / len(pixels) * 100)
                })
                
                # Remove used pixels
                pixels = pixels[~close]
        
        return colors
    
    def _analyze_composition(self, img_array: np.ndarray) -> Dict:
        """Analyze image composition"""
        h, w = img_array.shape[:2]
        
        # Divide into regions
        regions = {
            'top_left': img_array[:h//2, :w//2],
            'top_right': img_array[:h//2, w//2:],
            'bottom_left': img_array[h//2:, :w//2],
            'bottom_right': img_array[h//2:, w//2:]
        }
        
        # Analyze each region
        region_analysis = {}
        for name, region in regions.items():
            region_analysis[name] = {
                'brightness': float(region.mean()),
                'variance': float(region.std())
            }
        
        # Detect balance
        top_brightness = (region_analysis['top_left']['brightness'] + 
                         region_analysis['top_right']['brightness']) / 2
        bottom_brightness = (region_analysis['bottom_left']['brightness'] + 
                            region_analysis['bottom_right']['brightness']) / 2
        
        balance = 'balanced' if abs(top_brightness - bottom_brightness) < 30 else 'unbalanced'
        
        return {
            'regions': region_analysis,
            'balance': balance,
            'focal_point': self._detect_focal_point(region_analysis)
        }
    
    def _detect_focal_point(self, region_analysis: Dict) -> str:
        """Detect likely focal point"""
        # Find region with highest variance (most detail)
        max_var = 0
        focal = 'center'
        
        for name, data in region_analysis.items():
            if data['variance'] > max_var:
                max_var = data['variance']
                focal = name
        
        return focal
    
    def _semantic_full(self, img_array: np.ndarray, colors: List[Dict]) -> Dict:
        """Full image semantic understanding"""
        # Determine overall mood
        avg_brightness = img_array.mean()
        
        if avg_brightness > 180:
            mood = 'bright_cheerful'
        elif avg_brightness > 120:
            mood = 'neutral'
        else:
            mood = 'dark_moody'
        
        # Determine complexity
        complexity = img_array.std()
        
        return {
            'mood': mood,
            'complexity': 'high' if complexity > 50 else 'medium' if complexity > 20 else 'low',
            'color_diversity': len(colors),
            'likely_category': self._categorize_image(avg_brightness, complexity, colors)
        }
    
    def _categorize_image(self, brightness: float, complexity: float, colors: List[Dict]) -> str:
        """Categorize image type"""
        if complexity < 20:
            return 'abstract/minimal'
        elif len(colors) > 3 and complexity > 50:
            return 'complex/detailed'
        elif brightness > 180:
            return 'bright/vibrant'
        elif brightness < 80:
            return 'dark/dramatic'
        else:
            return 'balanced/natural'
    
    def _build_color_emotion_map(self) -> Dict:
        """Build color to emotion mapping"""
        return {
            'red': ['passionate', 'energetic', 'intense', 'bold'],
            'orange': ['joyful', 'warm', 'enthusiastic', 'creative'],
            'yellow': ['happy', 'optimistic', 'bright', 'cheerful'],
            'green': ['peaceful', 'natural', 'balanced', 'calm'],
            'cyan': ['cool', 'refreshing', 'clear', 'tranquil'],
            'blue': ['calm', 'trustworthy', 'serene', 'deep'],
            'purple': ['mysterious', 'spiritual', 'luxurious', 'creative'],
            'magenta': ['vibrant', 'bold', 'energetic', 'passionate'],
            'pink': ['gentle', 'romantic', 'soft', 'nurturing']
        }
    
    def get_stats(self) -> Dict:
        """Get engine statistics"""
        return self.stats.copy()


# Demo
if __name__ == '__main__':
    print("👁️  Neural Vision Engine Module")
    print("="*50)
    
    # Create test image
    test_img = Image.new('RGB', (400, 300))
    from PIL import ImageDraw
    draw = ImageDraw.Draw(test_img)
    
    # Draw gradient
    for y in range(300):
        hue = int((y / 300) * 255)
        r, g, b = colorsys.hsv_to_rgb(hue/255, 1.0, 1.0)
        color = (int(r*255), int(g*255), int(b*255))
        draw.line([(0, y), (400, y)], fill=color)
    
    # Analyze
    engine = NeuralVisionEngine()
    
    # Point analysis
    result = engine.analyze(test_img, 200, 150)
    print(f"\nPoint analysis at (200, 150):")
    print(f"  Color: {result['color']['name']} ({result['color']['hex']})")
    print(f"  Emotion: {result['emotion']['primary']} (intensity: {result['emotion']['intensity']:.2f})")
    print(f"  Texture: {result['context']['texture']}")
    
    # Full analysis
    full_result = engine.analyze(test_img)
    print(f"\nFull image analysis:")
    print(f"  Dominant colors: {len(full_result['dominant_colors'])}")
    print(f"  Mood: {full_result['semantic']['mood']}")
    print(f"  Category: {full_result['semantic']['likely_category']}")
    
    print(f"\n✅ Module ready for production!")
