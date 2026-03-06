"""
ULTIMATE INTEGRATION
Connects all AI systems for maximum power!
"""

import sys
import os

# Add paths
sys.path.insert(0, 'src')
sys.path.insert(0, 'synesthetic_image_format')

from PIL import Image
import numpy as np

# Import all AI systems
from src.ml.ultimate_ai_engine import ultimate_ai
from synesthetic_image_format.vision_engine.deep_semantic_analyzer import deep_analyzer
from synesthetic_image_format.audio_engine.synesthetic_audio import audio_engine
from synesthetic_image_format.audio_engine.talking_image import talking_engine
from synesthetic_image_format.core.realtime_tracker import RealtimeAudioTracker


class UltimateAISystem:
    """
    THE ULTIMATE AI SYSTEM
    Combines all AI engines for maximum understanding and sound generation
    """
    
    def __init__(self):
        self.ultimate_ai = ultimate_ai
        self.deep_analyzer = deep_analyzer
        self.audio_engine = audio_engine
        self.talking_engine = talking_engine
        
        print("🚀 ULTIMATE AI SYSTEM INITIALIZED")
        print("="*60)
        print("✅ Ultimate AI Engine (10 levels)")
        print("✅ Deep Semantic Analyzer (millions of categories)")
        print("✅ Audio Synthesis Engine")
        print("✅ Talking Image Engine")
        print("✅ Real-time Tracker")
        print("="*60)
    
    def analyze_everything(self, image: Image.Image, x: int, y: int) -> dict:
        """
        COMPLETE ANALYSIS using all AI systems
        Returns EVERYTHING about a point in an image
        """
        print(f"\n🧠 Analyzing point ({x}, {y})...")
        
        # 1. Ultimate AI - 10 levels of abstraction
        print("  → Ultimate AI (10 levels)...")
        ultimate_result = self.ultimate_ai.understand_anything(image, x, y)
        
        # 2. Deep Semantic - Millions of categories
        print("  → Deep Semantic Analysis...")
        semantic_result = self.deep_analyzer.analyze_deeply(image, x, y)
        
        # 3. Combine results
        complete_analysis = {
            'ultimate_understanding': ultimate_result,
            'semantic_understanding': semantic_result,
            'combined_sound': self._combine_sounds(
                ultimate_result['sound_profile'],
                semantic_result['sound_profile']
            )
        }
        
        print("✅ Complete analysis done!")
        return complete_analysis
    
    def generate_ultimate_sound(self, analysis: dict, duration: float = 2.0) -> np.ndarray:
        """
        Generate ULTIMATE sound from complete analysis
        Combines all sound profiles for richest audio
        """
        print(f"\n🎵 Generating ultimate sound ({duration}s)...")
        
        sound_profile = analysis['combined_sound']
        
        # Create zone for audio engine
        zone = {
            'base_frequency': sound_profile['base_frequency'],
            'harmonics': sound_profile['harmonics'],
            'waveform': sound_profile['waveform'],
            'envelope': sound_profile['envelope'],
            'effects': sound_profile['effects'],
            'volume': sound_profile['volume']
        }
        
        # Generate audio
        audio = self.audio_engine.generate_zone_audio(zone, duration)
        
        print("✅ Ultimate sound generated!")
        return audio
    
    def make_image_talk_ultimate(self, image: Image.Image, detail_level: str = 'detailed') -> dict:
        """
        Make image describe itself with ULTIMATE understanding
        """
        print(f"\n🗣️  Generating ultimate description ({detail_level})...")
        
        # Sample multiple points
        w, h = image.size
        points = [
            (w//4, h//4),
            (3*w//4, h//4),
            (w//2, h//2),
            (w//4, 3*h//4),
            (3*w//4, 3*h//4)
        ]
        
        descriptions = []
        
        for i, (x, y) in enumerate(points):
            # Ultimate analysis
            analysis = self.analyze_everything(image, x, y)
            
            # Generate description from all levels
            desc = self._generate_ultimate_description(analysis, detail_level)
            descriptions.append(desc)
        
        # Combine
        full_text = "\n\n".join(descriptions)
        
        # Generate audio
        audio = self.talking_engine.text_to_speech_simple(full_text)
        
        print("✅ Ultimate talking image created!")
        
        return {
            'text': full_text,
            'audio': audio,
            'points': points,
            'descriptions': descriptions
        }
    
    def create_realtime_tracker(self, image: Image.Image) -> RealtimeAudioTracker:
        """
        Create real-time tracker with ULTIMATE AI
        """
        print("\n🎯 Creating ultimate real-time tracker...")
        
        tracker = RealtimeAudioTracker(
            image,
            self.deep_analyzer,  # Use deep analyzer for real-time
            self.audio_engine
        )
        
        print("✅ Ultimate tracker ready!")
        return tracker
    
    def _combine_sounds(self, sound1: dict, sound2: dict) -> dict:
        """
        Combine two sound profiles into ultimate sound
        """
        # Average frequencies
        base_freq = (sound1['base_frequency'] + sound2['base_frequency']) / 2
        
        # Combine harmonics (take best from both)
        harmonics = list(set(sound1.get('harmonics', []) + sound2.get('harmonics', [])))
        harmonics.sort()
        harmonics = harmonics[:8]  # Keep top 8
        
        # Choose richer waveform
        waveforms = [sound1.get('waveform', 'sine'), sound2.get('waveform', 'sine')]
        waveform = 'square' if 'square' in waveforms else waveforms[0]
        
        # Combine effects
        effects = list(set(sound1.get('effects', []) + sound2.get('effects', [])))
        
        # Average envelope
        env1 = sound1.get('envelope', {})
        env2 = sound2.get('envelope', {})
        envelope = {
            'attack': (env1.get('attack', 0.1) + env2.get('attack', 0.1)) / 2,
            'decay': (env1.get('decay', 0.2) + env2.get('decay', 0.2)) / 2,
            'sustain': (env1.get('sustain', 0.7) + env2.get('sustain', 0.7)) / 2,
            'release': (env1.get('release', 0.3) + env2.get('release', 0.3)) / 2
        }
        
        # Average volume
        volume = (sound1.get('volume', 0.8) + sound2.get('volume', 0.8)) / 2
        
        return {
            'base_frequency': base_freq,
            'harmonics': harmonics,
            'waveform': waveform,
            'effects': effects,
            'envelope': envelope,
            'volume': volume
        }
    
    def _generate_ultimate_description(self, analysis: dict, detail_level: str) -> str:
        """
        Generate description from ultimate analysis
        """
        ultimate = analysis['ultimate_understanding']
        semantic = analysis['semantic_understanding']
        
        if detail_level == 'brief':
            return self._brief_ultimate_description(ultimate, semantic)
        elif detail_level == 'detailed':
            return self._detailed_ultimate_description(ultimate, semantic)
        else:
            return self._medium_ultimate_description(ultimate, semantic)
    
    def _brief_ultimate_description(self, ultimate: dict, semantic: dict) -> str:
        """Brief description"""
        essence = ultimate.get('essence', 'pure being')
        return f"This embodies {essence}."
    
    def _medium_ultimate_description(self, ultimate: dict, semantic: dict) -> str:
        """Medium description"""
        levels = ultimate['abstraction_levels']
        
        # Physical
        physical = levels[0]
        color = f"RGB({physical['rgb'][0]}, {physical['rgb'][1]}, {physical['rgb'][2]})"
        
        # Emotional
        emotional = levels[2]
        emotion = emotional['primary_emotion']
        
        # Symbolic
        symbolic = levels[3]
        symbols = ', '.join(symbolic['symbols'][:2])
        
        return f"A {color} area expressing {emotion}, symbolizing {symbols}."
    
    def _detailed_ultimate_description(self, ultimate: dict, semantic: dict) -> str:
        """Detailed description with all 10 levels"""
        levels = ultimate['abstraction_levels']
        
        desc = []
        
        # Physical (Level 0)
        physical = levels[0]
        desc.append(f"PHYSICAL: RGB({physical['rgb'][0]}, {physical['rgb'][1]}, {physical['rgb'][2]}), "
                   f"Luminance: {physical['luminance']:.1f}, Energy: {physical['energy']:.2f}")
        
        # Perceptual (Level 1)
        perceptual = levels[1]
        desc.append(f"PERCEPTUAL: {perceptual['color_name']}, {perceptual['texture']} texture, "
                   f"{perceptual['pattern']} pattern")
        
        # Emotional (Level 2)
        emotional = levels[2]
        desc.append(f"EMOTIONAL: {emotional['primary_emotion']} (intensity: {emotional['intensity']:.0%}), "
                   f"valence: {emotional['valence']:.2f}, arousal: {emotional['arousal']:.2f}")
        
        # Symbolic (Level 3)
        symbolic = levels[3]
        desc.append(f"SYMBOLIC: {', '.join(symbolic['symbols'][:3])}")
        
        # Cultural (Level 4)
        cultural = levels[4]
        desc.append(f"CULTURAL: Western: {', '.join(cultural['western'][:2])}, "
                   f"Eastern: {', '.join(cultural['eastern'][:2])}")
        
        # Psychological (Level 5)
        psychological = levels[5]
        desc.append(f"PSYCHOLOGICAL: {psychological['psychological_state']}, "
                   f"traits: {', '.join(psychological['personality_traits'][:2])}")
        
        # Philosophical (Level 6)
        philosophical = levels[6]
        desc.append(f"PHILOSOPHICAL: {philosophical['existential_meaning']}")
        
        # Spiritual (Level 7)
        spiritual = levels[7]
        desc.append(f"SPIRITUAL: {spiritual['chakra_alignment']}, "
                   f"vibration: {spiritual['vibrational_frequency']:.1f} Hz, "
                   f"consciousness: {spiritual['consciousness_level']:.1f}/10")
        
        # Universal (Level 8)
        universal = levels[8]
        desc.append(f"UNIVERSAL: {universal['archetypal_pattern']}, {universal['cosmic_principle']}")
        
        # Essence (Level 9)
        essence = levels[9]
        desc.append(f"ESSENCE: {essence['essence']}")
        
        return "\n".join(desc)
    
    def save_ultimate_analysis(self, image_path: str, output_dir: str = 'ultimate_analysis'):
        """
        Save complete ultimate analysis to files
        """
        print(f"\n💾 Saving ultimate analysis...")
        
        os.makedirs(output_dir, exist_ok=True)
        
        # Load image
        image = Image.open(image_path)
        
        # Analyze center
        x, y = image.width // 2, image.height // 2
        analysis = self.analyze_everything(image, x, y)
        
        # Save JSON
        import json
        json_path = os.path.join(output_dir, 'ultimate_analysis.json')
        with open(json_path, 'w') as f:
            # Convert numpy arrays to lists for JSON
            json_data = self._make_json_serializable(analysis)
            json.dump(json_data, f, indent=2)
        
        print(f"✅ Saved JSON: {json_path}")
        
        # Save audio
        audio = self.generate_ultimate_sound(analysis, duration=5.0)
        audio_path = os.path.join(output_dir, 'ultimate_sound.wav')
        self.audio_engine.save_audio(audio, audio_path)
        
        print(f"✅ Saved audio: {audio_path}")
        
        # Save description
        talking = self.make_image_talk_ultimate(image, detail_level='detailed')
        desc_path = os.path.join(output_dir, 'ultimate_description.txt')
        with open(desc_path, 'w') as f:
            f.write(talking['text'])
        
        print(f"✅ Saved description: {desc_path}")
        
        # Save talking audio
        talking_audio_path = os.path.join(output_dir, 'talking_ultimate.wav')
        self.audio_engine.save_audio(talking['audio'], talking_audio_path)
        
        print(f"✅ Saved talking audio: {talking_audio_path}")
        
        print(f"\n🎉 Complete ultimate analysis saved to {output_dir}/")
    
    def _make_json_serializable(self, obj):
        """Convert numpy arrays and other non-serializable objects"""
        if isinstance(obj, dict):
            return {k: self._make_json_serializable(v) for k, v in obj.items()}
        elif isinstance(obj, list):
            return [self._make_json_serializable(item) for item in obj]
        elif isinstance(obj, np.ndarray):
            return obj.tolist()
        elif isinstance(obj, (np.int64, np.int32)):
            return int(obj)
        elif isinstance(obj, (np.float64, np.float32)):
            return float(obj)
        else:
            return obj


# Create global instance
ultimate_system = UltimateAISystem()


def demo():
    """
    Demo of ultimate AI system
    """
    print("\n" + "="*60)
    print("🚀 ULTIMATE AI SYSTEM DEMO")
    print("="*60)
    
    # Create test image
    print("\n📸 Creating test image...")
    test_image = Image.new('RGB', (400, 300))
    from PIL import ImageDraw
    draw = ImageDraw.Draw(test_image)
    
    # Draw gradient
    for y in range(300):
        hue = int((y / 300) * 255)
        import colorsys
        r, g, b = colorsys.hsv_to_rgb(hue/255, 1.0, 1.0)
        color = (int(r*255), int(g*255), int(b*255))
        draw.line([(0, y), (400, y)], fill=color)
    
    test_image.save('test_ultimate.png')
    print("✅ Test image created: test_ultimate.png")
    
    # Analyze
    print("\n🧠 Running ultimate analysis...")
    analysis = ultimate_system.analyze_everything(test_image, 200, 150)
    
    # Print results
    print("\n📊 RESULTS:")
    print("-"*60)
    
    # Show essence
    print(f"\n✨ ESSENCE: {analysis['ultimate_understanding']['essence']}")
    
    # Show some levels
    levels = analysis['ultimate_understanding']['abstraction_levels']
    print(f"\n🎨 PHYSICAL: {levels[0]['rgb']}")
    print(f"😊 EMOTIONAL: {levels[2]['primary_emotion']}")
    print(f"🔮 SYMBOLIC: {levels[3]['symbols'][:3]}")
    print(f"🌍 CULTURAL (Western): {levels[4]['western'][:2]}")
    print(f"🧘 SPIRITUAL: {levels[7]['chakra_alignment']}")
    
    # Generate sound
    print("\n🎵 Generating sound...")
    audio = ultimate_system.generate_ultimate_sound(analysis, duration=2.0)
    ultimate_system.audio_engine.save_audio(audio, 'test_ultimate_sound.wav')
    print("✅ Sound saved: test_ultimate_sound.wav")
    
    # Make it talk
    print("\n🗣️  Making image talk...")
    talking = ultimate_system.make_image_talk_ultimate(test_image, detail_level='medium')
    print(f"\n📝 DESCRIPTION:\n{talking['text'][:200]}...")
    
    # Save everything
    print("\n💾 Saving complete analysis...")
    ultimate_system.save_ultimate_analysis('test_ultimate.png')
    
    print("\n" + "="*60)
    print("🎉 DEMO COMPLETE!")
    print("="*60)
    print("\nCheck the 'ultimate_analysis' folder for all outputs!")


if __name__ == '__main__':
    demo()
