"""
Talking Image System
Images that describe themselves with voice!
"""

import numpy as np
from PIL import Image
from typing import Dict, List, Optional
import json


class TalkingImageEngine:
    """
    Generate voice descriptions of images
    Text-to-speech for image content
    """
    
    def __init__(self):
        self.voice_cache = {}
        self.description_templates = self._load_templates()
        
    def generate_description(self, analysis: Dict, detail_level: str = 'medium') -> str:
        """
        Generate natural language description of image
        
        Args:
            analysis: Deep analysis from DeepSemanticAnalyzer
            detail_level: 'brief', 'medium', 'detailed', 'poetic'
        """
        if detail_level == 'brief':
            return self._brief_description(analysis)
        elif detail_level == 'detailed':
            return self._detailed_description(analysis)
        elif detail_level == 'poetic':
            return self._poetic_description(analysis)
        else:
            return self._medium_description(analysis)
    
    def _brief_description(self, analysis: Dict) -> str:
        """Brief one-sentence description"""
        pixel = analysis['analysis']['pixel']
        semantic = analysis['analysis']['semantic']
        emotional = analysis['analysis']['emotional']
        
        color = pixel['color_name']
        category = semantic['primary_category']
        emotion = emotional['primary_emotion']
        
        return f"A {emotion} {color} area, possibly {category}."
    
    def _medium_description(self, analysis: Dict) -> str:
        """Medium-length description"""
        pixel = analysis['analysis']['pixel']
        texture = analysis['analysis']['texture']
        semantic = analysis['analysis']['semantic']
        emotional = analysis['analysis']['emotional']
        natural = analysis['analysis']['natural_sound']
        
        color = pixel['color_name']
        temp = pixel['temperature']
        category = semantic['primary_category']
        emotion = emotional['primary_emotion']
        
        # Texture description
        if texture['smoothness'] > 0.7:
            texture_desc = "smooth and uniform"
        elif texture['edge_density'] > 0.5:
            texture_desc = "detailed and textured"
        else:
            texture_desc = "moderately textured"
        
        # Build description
        desc = f"This is a {temp} {color} area with a {emotion} feeling. "
        desc += f"The texture appears {texture_desc}. "
        desc += f"It resembles {category}, "
        desc += f"with a natural sound quality of {natural.get('description', 'ambient tones')}."
        
        return desc
    
    def _detailed_description(self, analysis: Dict) -> str:
        """Detailed multi-sentence description"""
        pixel = analysis['analysis']['pixel']
        texture = analysis['analysis']['texture']
        semantic = analysis['analysis']['semantic']
        emotional = analysis['analysis']['emotional']
        cultural = analysis['analysis']['cultural']
        position = analysis['analysis']['position']
        natural = analysis['analysis']['natural_sound']
        
        desc = []
        
        # Color analysis
        color = pixel['color_name']
        hsv = pixel['hsv']
        desc.append(f"The color is {color}, with a hue of {hsv[0]:.0f} degrees, "
                   f"saturation of {hsv[1]:.0f}%, and brightness of {hsv[2]:.0f}%.")
        
        # Emotional content
        emotion = emotional['primary_emotion']
        intensity = emotional['intensity']
        desc.append(f"This evokes a {emotion} emotion with {intensity:.0%} intensity.")
        
        # Cultural meaning
        if 'universal' in cultural:
            meanings = ', '.join(cultural['universal'][:3])
            desc.append(f"Culturally, this color represents {meanings}.")
        
        # Texture
        if texture['smoothness'] > 0.7:
            desc.append("The texture is very smooth and uniform.")
        elif texture['complexity'] > 0.5:
            desc.append("The texture shows complex patterns and details.")
        else:
            desc.append("The texture has moderate variation.")
        
        # Semantic content
        category = semantic['primary_category']
        desc.append(f"The visual content suggests {category}.")
        
        # Position meaning
        desc.append(f"Positioned in the {position['vertical_meaning']} "
                   f"and {position['horizontal_meaning']} of the composition.")
        
        # Natural sound
        desc.append(f"If this were to make a sound, it would be like "
                   f"{natural.get('description', 'a gentle ambient tone')}.")
        
        return " ".join(desc)
    
    def _poetic_description(self, analysis: Dict) -> str:
        """Poetic, artistic description"""
        pixel = analysis['analysis']['pixel']
        emotional = analysis['analysis']['emotional']
        natural = analysis['analysis']['natural_sound']
        position = analysis['analysis']['position']
        
        color = pixel['color_name']
        emotion = emotional['primary_emotion']
        
        # Poetic templates
        poems = [
            f"In the {position['vertical_meaning']}, a {color} whisper speaks of {emotion} dreams, "
            f"singing the song of {natural.get('description', 'silent beauty')}.",
            
            f"Here lies {color}, {emotion} and free, "
            f"echoing with the voice of {natural.get('description', 'nature itself')}.",
            
            f"A {color} moment frozen in time, "
            f"where {emotion} feelings dance and chime, "
            f"with sounds of {natural.get('description', 'distant memories')}.",
        ]
        
        import random
        return random.choice(poems)
    
    def text_to_speech_simple(self, text: str) -> np.ndarray:
        """
        Convert text to speech-like audio
        (Simplified - uses phoneme-to-tone mapping)
        """
        # Phoneme to frequency mapping (simplified)
        phoneme_map = {
            'a': 440,  # A4
            'e': 330,  # E4
            'i': 523,  # C5
            'o': 392,  # G4
            'u': 294,  # D4
            ' ': 0,    # Silence
        }
        
        sample_rate = 44100
        phoneme_duration = 0.1  # 100ms per phoneme
        
        audio_segments = []
        
        for char in text.lower():
            if char in phoneme_map:
                freq = phoneme_map[char]
                
                if freq == 0:
                    # Silence
                    segment = np.zeros(int(sample_rate * phoneme_duration * 0.5))
                else:
                    # Generate tone
                    t = np.linspace(0, phoneme_duration, 
                                   int(sample_rate * phoneme_duration), False)
                    segment = np.sin(2 * np.pi * freq * t)
                    
                    # Apply envelope
                    envelope = np.exp(-t * 10)  # Decay
                    segment *= envelope
                
                audio_segments.append(segment)
        
        # Concatenate
        if audio_segments:
            audio = np.concatenate(audio_segments)
            # Normalize
            audio = audio / np.max(np.abs(audio)) * 0.5
            return audio
        
        return np.array([])
    
    def generate_talking_image_audio(self, image: Image.Image, 
                                    analyzer, audio_engine,
                                    detail_level: str = 'medium') -> Dict:
        """
        Generate complete talking image audio
        
        Returns:
            Dict with description text and audio
        """
        # Sample multiple points for comprehensive description
        w, h = image.size
        sample_points = [
            (w // 4, h // 4),      # Top-left
            (3 * w // 4, h // 4),  # Top-right
            (w // 2, h // 2),      # Center
            (w // 4, 3 * h // 4),  # Bottom-left
            (3 * w // 4, 3 * h // 4)  # Bottom-right
        ]
        
        descriptions = []
        
        for i, (x, y) in enumerate(sample_points):
            analysis = analyzer.analyze_deeply(image, x, y)
            desc = self.generate_description(analysis, detail_level)
            
            # Add position context
            positions = ['top-left', 'top-right', 'center', 'bottom-left', 'bottom-right']
            full_desc = f"In the {positions[i]}: {desc}"
            descriptions.append(full_desc)
        
        # Combine descriptions
        full_text = " ".join(descriptions)
        
        # Generate audio (simplified TTS)
        audio = self.text_to_speech_simple(full_text)
        
        return {
            'text': full_text,
            'audio': audio,
            'sample_points': sample_points,
            'individual_descriptions': descriptions
        }
    
    def generate_area_description(self, image: Image.Image, x: int, y: int,
                                  analyzer, detail_level: str = 'brief') -> Dict:
        """Generate description for specific area"""
        analysis = analyzer.analyze_deeply(image, x, y)
        description = self.generate_description(analysis, detail_level)
        audio = self.text_to_speech_simple(description)
        
        return {
            'text': description,
            'audio': audio,
            'position': (x, y),
            'analysis': analysis
        }
    
    def _load_templates(self) -> Dict:
        """Load description templates"""
        return {
            'color': [
                "The color {color} dominates this area",
                "A {temperature} {color} tone fills the space",
                "{color} creates a {emotion} atmosphere"
            ],
            'texture': [
                "The texture is {smoothness}",
                "Surface details show {complexity}",
                "Pattern appears {pattern_type}"
            ],
            'semantic': [
                "This resembles {category}",
                "Visual elements suggest {category}",
                "The scene depicts {category}"
            ]
        }
    
    def save_talking_image(self, image_path: str, output_path: str,
                          analyzer, audio_engine):
        """
        Create a complete talking image package
        """
        image = Image.open(image_path)
        
        # Generate talking audio
        talking_data = self.generate_talking_image_audio(
            image, analyzer, audio_engine, detail_level='detailed'
        )
        
        # Save audio
        audio_path = output_path.replace('.json', '.wav')
        audio_engine.save_audio(talking_data['audio'], audio_path)
        
        # Save metadata
        metadata = {
            'image_path': image_path,
            'audio_path': audio_path,
            'description': talking_data['text'],
            'sample_points': talking_data['sample_points'],
            'individual_descriptions': talking_data['individual_descriptions']
        }
        
        with open(output_path, 'w') as f:
            json.dump(metadata, f, indent=2)
        
        print(f"✅ Talking image saved:")
        print(f"   Audio: {audio_path}")
        print(f"   Metadata: {output_path}")
        
        return metadata


# Global instance
talking_engine = TalkingImageEngine()


if __name__ == '__main__':
    print("🗣️ Talking Image Engine initialized")
    print("Images can now describe themselves!")
