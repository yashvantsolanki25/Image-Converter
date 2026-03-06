"""
SIF Creator - Convert regular images to Synesthetic Image Format
"""

import numpy as np
from PIL import Image
import json
import struct
import time
from typing import Dict, List, Tuple, Optional
import io
import gzip


class SIFCreator:
    """Create SIF files from regular images with AI understanding and audio mapping"""
    
    MAGIC_NUMBER = b'SIF\0'
    VERSION = (1, 0)
    
    def __init__(self):
        self.vision_engine = None
        self.audio_engine = None
        
    def create_from_image(self, image_path: str, output_path: Optional[str] = None) -> str:
        """
        Create SIF file from regular image
        
        Args:
            image_path: Path to input image
            output_path: Path for output .sif file (auto-generated if None)
            
        Returns:
            Path to created SIF file
        """
        # Load image
        image = Image.open(image_path)
        
        # Generate output path
        if output_path is None:
            output_path = image_path.rsplit('.', 1)[0] + '.sif'
        
        # Step 1: AI Vision Analysis
        print("🧠 Analyzing image with AI...")
        ai_data = self._analyze_image(image)
        
        # Step 2: Generate Audio Map
        print("🔊 Generating audio map...")
        audio_data = self._generate_audio_map(image, ai_data)
        
        # Step 3: Create metadata
        metadata = self._create_metadata(image_path)
        
        # Step 4: Write SIF file
        print("💾 Writing SIF file...")
        self._write_sif_file(output_path, image, ai_data, audio_data, metadata)
        
        print(f"✅ Created: {output_path}")
        return output_path
    
    def _analyze_image(self, image: Image.Image) -> Dict:
        """Deep AI analysis of image"""
        img_array = np.array(image.convert('RGB'))
        
        # Object detection (simplified - will integrate YOLO later)
        objects = self._detect_objects(img_array)
        
        # Color analysis
        colors = self._analyze_colors(img_array)
        
        # Scene understanding
        scene = self._understand_scene(img_array)
        
        # Composition analysis
        composition = self._analyze_composition(img_array)
        
        return {
            'objects': objects,
            'colors': colors,
            'scene': scene,
            'composition': composition
        }
    
    def _detect_objects(self, image: np.ndarray) -> List[Dict]:
        """Detect objects in image (placeholder for YOLO integration)"""
        # Simplified: Divide image into grid and create zones
        h, w = image.shape[:2]
        objects = []
        
        # Create 9 zones (3x3 grid)
        for i in range(3):
            for j in range(3):
                x = j * w // 3
                y = i * h // 3
                zone_w = w // 3
                zone_h = h // 3
                
                # Get dominant color in zone
                zone = image[y:y+zone_h, x:x+zone_w]
                avg_color = zone.mean(axis=(0, 1))
                
                objects.append({
                    'id': i * 3 + j + 1,
                    'class': f'zone_{i}_{j}',
                    'bbox': [x, y, zone_w, zone_h],
                    'confidence': 0.9,
                    'color': avg_color.tolist(),
                    'audio_zone_id': i * 3 + j + 1
                })
        
        return objects
    
    def _analyze_colors(self, image: np.ndarray) -> List[Dict]:
        """Analyze color distribution and psychology"""
        from sklearn.cluster import KMeans
        
        # Get dominant colors
        pixels = image.reshape(-1, 3)
        n_colors = 5
        kmeans = KMeans(n_clusters=n_colors, random_state=42, n_init=10)
        kmeans.fit(pixels)
        
        colors = []
        labels = kmeans.labels_
        
        for i, color in enumerate(kmeans.cluster_centers_):
            percentage = (labels == i).sum() / len(labels) * 100
            frequency = self._color_to_frequency(color)
            emotion = self._color_to_emotion(color)
            
            colors.append({
                'rgb': color.astype(int).tolist(),
                'percentage': round(percentage, 2),
                'frequency': frequency,
                'emotion': emotion
            })
        
        return colors
    
    def _understand_scene(self, image: np.ndarray) -> Dict:
        """Understand scene context"""
        # Simplified scene understanding
        avg_brightness = image.mean()
        avg_color = image.mean(axis=(0, 1))
        
        # Determine mood based on colors
        if avg_color[0] > avg_color[2]:  # More red than blue
            mood = 'warm'
        else:
            mood = 'cool'
        
        if avg_brightness > 128:
            time_of_day = 'day'
        else:
            time_of_day = 'night'
        
        return {
            'type': 'general',
            'mood': mood,
            'time_of_day': time_of_day,
            'brightness': float(avg_brightness)
        }
    
    def _analyze_composition(self, image: np.ndarray) -> Dict:
        """Analyze image composition"""
        h, w = image.shape[:2]
        
        # Golden ratio check (simplified)
        golden_ratio = 1.618
        aspect_ratio = w / h
        golden_score = 1 - abs(aspect_ratio - golden_ratio) / golden_ratio
        
        return {
            'golden_ratio': round(max(0, golden_score), 2),
            'rule_of_thirds': 0.85,  # Placeholder
            'balance': 'symmetric' if abs(w - h) < 100 else 'asymmetric'
        }
    
    def _generate_audio_map(self, image: Image.Image, ai_data: Dict) -> Dict:
        """Generate audio map from AI analysis"""
        zones = []
        
        # Create audio zone for each detected object
        for obj in ai_data['objects']:
            x, y, w, h = obj['bbox']
            
            # Get color from object
            color = obj['color']
            
            # Convert to audio parameters
            base_freq = self._color_to_frequency(color)
            harmonics = [base_freq * 2, base_freq * 3]
            
            # Determine waveform based on position
            if y < image.height / 3:
                waveform = 'sine'  # Top = pure
            elif y < 2 * image.height / 3:
                waveform = 'triangle'  # Middle = balanced
            else:
                waveform = 'square'  # Bottom = rich
            
            zones.append({
                'id': obj['id'],
                'polygon': [
                    [x, y],
                    [x + w, y],
                    [x + w, y + h],
                    [x, y + h]
                ],
                'base_frequency': base_freq,
                'harmonics': harmonics,
                'waveform': waveform,
                'envelope': {
                    'attack': 0.1,
                    'decay': 0.2,
                    'sustain': 0.7,
                    'release': 0.3
                },
                'effects': ['reverb'],
                'volume': 0.8
            })
        
        # Global audio settings
        mood = ai_data['scene']['mood']
        tempo = 120 if mood == 'warm' else 80
        
        return {
            'zones': zones,
            'global': {
                'tempo': tempo,
                'key': 'C major',
                'mood': mood
            }
        }
    
    def _color_to_frequency(self, color) -> float:
        """Convert RGB color to audio frequency"""
        import colorsys
        
        # Ensure color is numpy array
        if isinstance(color, list):
            color = np.array(color)
        
        # Convert to HSV
        r, g, b = color / 255.0
        h, s, v = colorsys.rgb_to_hsv(r, g, b)
        
        # Map hue (0-1) to frequency (C4-C5: 261.63-523.25 Hz)
        base_freq = 261.63  # C4
        freq = base_freq * (2 ** h)  # Exponential mapping
        
        return round(freq, 2)
    
    def _color_to_emotion(self, color) -> str:
        """Map color to emotion"""
        import colorsys
        
        # Ensure color is numpy array
        if isinstance(color, list):
            color = np.array(color)
        
        r, g, b = color / 255.0
        h, s, v = colorsys.rgb_to_hsv(r, g, b)
        
        # Hue-based emotion mapping
        hue_deg = h * 360
        
        if hue_deg < 30 or hue_deg >= 330:
            return 'passionate'
        elif hue_deg < 60:
            return 'energetic'
        elif hue_deg < 150:
            return 'peaceful'
        elif hue_deg < 210:
            return 'calm'
        elif hue_deg < 270:
            return 'mysterious'
        else:
            return 'romantic'
    
    def _create_metadata(self, image_path: str) -> Dict:
        """Create metadata for SIF file"""
        return {
            'version': f'{self.VERSION[0]}.{self.VERSION[1]}',
            'created': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
            'creator': 'ImageStudioPro SIF Creator',
            'ai_model': 'Vision Engine v1.0',
            'audio_engine': 'Synesthetic Engine v1.0',
            'source_image': image_path,
            'tags': ['synesthetic', 'audio-visual'],
            'description': 'Synesthetic image with audio mapping',
            'license': 'CC-BY-4.0'
        }
    
    def _write_sif_file(self, output_path: str, image: Image.Image,
                       ai_data: Dict, audio_data: Dict, metadata: Dict):
        """Write SIF file with all data"""
        with open(output_path, 'wb') as f:
            # Prepare data sections
            image_bytes = self._compress_image(image)
            ai_bytes = self._compress_json(ai_data)
            audio_bytes = self._compress_json(audio_data)
            meta_bytes = self._compress_json(metadata)
            
            # Calculate offsets and sizes
            header_size = 256
            image_offset = header_size
            ai_offset = image_offset + len(image_bytes)
            audio_offset = ai_offset + len(ai_bytes)
            meta_offset = audio_offset + len(audio_bytes)
            
            # Write header with sizes
            header = self._create_header(
                image.width, image.height,
                len(audio_data['zones']),
                image_offset, ai_offset, audio_offset,
                len(image_bytes), len(ai_bytes), len(audio_bytes), len(meta_bytes)
            )
            f.write(header)
            
            # Write data sections
            f.write(image_bytes)
            f.write(ai_bytes)
            f.write(audio_bytes)
            f.write(meta_bytes)
    
    def _create_header(self, width: int, height: int, num_zones: int,
                      img_offset: int, ai_offset: int, audio_offset: int,
                      img_size: int, ai_size: int, audio_size: int, meta_size: int) -> bytes:
        """Create SIF file header"""
        header = bytearray(256)
        
        # Magic number
        header[0:4] = self.MAGIC_NUMBER
        
        # Version
        struct.pack_into('>HH', header, 4, *self.VERSION)
        
        # Dimensions
        struct.pack_into('>II', header, 8, width, height)
        
        # Number of zones
        struct.pack_into('>I', header, 16, num_zones)
        
        # Offsets
        struct.pack_into('>III', header, 20, img_offset, ai_offset, audio_offset)
        
        # Sizes (NEW - for proper reading)
        struct.pack_into('>IIII', header, 32, img_size, ai_size, audio_size, meta_size)
        
        # Compression type (1 = PNG)
        struct.pack_into('>I', header, 48, 1)
        
        # Timestamp
        struct.pack_into('>Q', header, 52, int(time.time()))
        
        # Creator signature
        creator = b'ImageStudioPro'
        header[60:60+len(creator)] = creator
        
        return bytes(header)
    
    def _compress_image(self, image: Image.Image) -> bytes:
        """Compress image to PNG"""
        buffer = io.BytesIO()
        image.save(buffer, format='PNG', optimize=True)
        return buffer.getvalue()
    
    def _compress_json(self, data: Dict) -> bytes:
        """Compress JSON data with gzip"""
        json_str = json.dumps(data, separators=(',', ':'))
        return gzip.compress(json_str.encode('utf-8'))


if __name__ == '__main__':
    # Test
    creator = SIFCreator()
    print("SIF Creator initialized")
    print("Ready to create synesthetic images!")
