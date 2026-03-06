"""
SIF Player - Load and interact with Synesthetic Image Format files
"""

import numpy as np
from PIL import Image
import json
import struct
import gzip
import io
from typing import Dict, List, Tuple, Optional
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from audio_engine.synesthetic_audio import SynestheticAudioEngine


class SIFPlayer:
    """Load and play SIF files with interactive audio"""
    
    MAGIC_NUMBER = b'SIF\0'
    
    def __init__(self):
        self.image = None
        self.ai_data = None
        self.audio_data = None
        self.metadata = None
        self.audio_engine = SynestheticAudioEngine()
        self.loaded = False
        
    def load(self, sif_path: str) -> bool:
        """
        Load SIF file
        
        Args:
            sif_path: Path to .sif file
            
        Returns:
            True if loaded successfully
        """
        try:
            with open(sif_path, 'rb') as f:
                # Read and validate header
                header = f.read(256)
                if not self._validate_header(header):
                    print("❌ Invalid SIF file")
                    return False
                
                # Parse header
                width, height, num_zones, img_offset, ai_offset, audio_offset, \
                img_size, ai_size, audio_size, meta_size = self._parse_header(header)
                
                print(f"📊 Image: {width}x{height}, Zones: {num_zones}")
                
                # Read image data
                f.seek(img_offset)
                img_bytes = f.read(img_size)
                self.image = Image.open(io.BytesIO(img_bytes))
                
                # Read AI data
                f.seek(ai_offset)
                ai_bytes = f.read(ai_size)
                self.ai_data = self._decompress_json(ai_bytes)
                
                # Read audio data
                f.seek(audio_offset)
                audio_bytes = f.read(audio_size)
                self.audio_data = self._decompress_json(audio_bytes)
                
                # Read metadata
                meta_offset = audio_offset + audio_size
                f.seek(meta_offset)
                meta_bytes = f.read(meta_size)
                self.metadata = self._decompress_json(meta_bytes)
                
                self.loaded = True
                print("✅ SIF file loaded successfully")
                return True
                
        except Exception as e:
            print(f"❌ Error loading SIF: {e}")
            import traceback
            traceback.print_exc()
            return False
    
    def _validate_header(self, header: bytes) -> bool:
        """Validate SIF header"""
        return header[:4] == self.MAGIC_NUMBER
    
    def _parse_header(self, header: bytes) -> Tuple:
        """Parse SIF header"""
        # Version
        major, minor = struct.unpack_from('>HH', header, 4)
        
        # Dimensions
        width, height = struct.unpack_from('>II', header, 8)
        
        # Number of zones
        num_zones = struct.unpack_from('>I', header, 16)[0]
        
        # Offsets
        img_offset, ai_offset, audio_offset = struct.unpack_from('>III', header, 20)
        
        # Sizes
        img_size, ai_size, audio_size, meta_size = struct.unpack_from('>IIII', header, 32)
        
        return width, height, num_zones, img_offset, ai_offset, audio_offset, \
               img_size, ai_size, audio_size, meta_size
    
    def _decompress_json(self, data: bytes) -> Dict:
        """Decompress gzipped JSON"""
        json_str = gzip.decompress(data).decode('utf-8')
        return json.loads(json_str)
    
    def get_image(self) -> Optional[Image.Image]:
        """Get the visual image"""
        return self.image
    
    def get_zone_at_point(self, x: int, y: int) -> Optional[Dict]:
        """
        Get audio zone at specific coordinates
        
        Args:
            x, y: Pixel coordinates
            
        Returns:
            Zone data or None
        """
        if not self.loaded or not self.audio_data:
            return None
        
        for zone in self.audio_data['zones']:
            if self._point_in_polygon((x, y), zone['polygon']):
                return zone
        
        return None
    
    def _point_in_polygon(self, point: Tuple[int, int], 
                         polygon: List[List[int]]) -> bool:
        """Check if point is inside polygon"""
        x, y = point
        n = len(polygon)
        inside = False
        
        p1x, p1y = polygon[0]
        for i in range(1, n + 1):
            p2x, p2y = polygon[i % n]
            if y > min(p1y, p2y):
                if y <= max(p1y, p2y):
                    if x <= max(p1x, p2x):
                        if p1y != p2y:
                            xinters = (y - p1y) * (p2x - p1x) / (p2y - p1y) + p1x
                        if p1x == p2x or x <= xinters:
                            inside = not inside
            p1x, p1y = p2x, p2y
        
        return inside
    
    def play_area(self, x: int, y: int, duration: float = 1.0) -> np.ndarray:
        """
        Play audio for area at coordinates
        
        Args:
            x, y: Pixel coordinates
            duration: Duration in seconds
            
        Returns:
            Audio samples
        """
        if not self.loaded:
            print("❌ No SIF file loaded")
            return np.array([])
        
        # Find zone
        zone = self.get_zone_at_point(x, y)
        
        if zone:
            print(f"🔊 Playing zone {zone['id']} at ({x}, {y})")
            audio = self.audio_engine.generate_zone_audio(zone, duration)
            return audio
        else:
            # No zone found, play color at that point
            if self.image:
                pixel = self.image.getpixel((x, y))
                if isinstance(pixel, int):  # Grayscale
                    pixel = (pixel, pixel, pixel)
                print(f"🎨 Playing color {pixel} at ({x}, {y})")
                audio = self.audio_engine.color_to_audio(pixel[:3], duration)
                return audio
        
        return np.array([])
    
    def play_full(self, duration: float = 10.0) -> np.ndarray:
        """
        Play entire image as audio composition
        
        Args:
            duration: Total duration in seconds
            
        Returns:
            Complete audio composition
        """
        if not self.loaded:
            print("❌ No SIF file loaded")
            return np.array([])
        
        print(f"🎵 Generating full composition ({duration}s)...")
        audio = self.audio_engine.generate_full_composition(
            self.audio_data, duration
        )
        return audio
    
    def export_audio(self, output_path: str, duration: float = 10.0):
        """
        Export full audio composition to WAV file
        
        Args:
            output_path: Path for output WAV file
            duration: Duration in seconds
        """
        audio = self.play_full(duration)
        if len(audio) > 0:
            self.audio_engine.save_audio(audio, output_path)
            print(f"✅ Exported audio to {output_path}")
    
    def get_info(self) -> Dict:
        """Get information about loaded SIF"""
        if not self.loaded:
            return {}
        
        return {
            'image_size': self.image.size if self.image else None,
            'num_zones': len(self.audio_data['zones']) if self.audio_data else 0,
            'num_objects': len(self.ai_data['objects']) if self.ai_data else 0,
            'scene_mood': self.ai_data['scene']['mood'] if self.ai_data else None,
            'metadata': self.metadata
        }
    
    def print_info(self):
        """Print information about loaded SIF"""
        info = self.get_info()
        
        print("\n" + "="*50)
        print("📊 SIF FILE INFORMATION")
        print("="*50)
        
        if info:
            print(f"🖼️  Image Size: {info['image_size']}")
            print(f"🎵 Audio Zones: {info['num_zones']}")
            print(f"🧠 Detected Objects: {info['num_objects']}")
            print(f"🎭 Scene Mood: {info['scene_mood']}")
            
            if info['metadata']:
                print(f"\n📝 Metadata:")
                for key, value in info['metadata'].items():
                    print(f"   {key}: {value}")
        else:
            print("No SIF file loaded")
        
        print("="*50 + "\n")
    
    def interactive_mode(self):
        """
        Interactive mode - click to hear
        (Requires GUI - placeholder for now)
        """
        print("\n🎮 Interactive Mode")
        print("="*50)
        print("Commands:")
        print("  play <x> <y>  - Play audio at coordinates")
        print("  full          - Play full composition")
        print("  info          - Show file info")
        print("  export <file> - Export audio to WAV")
        print("  quit          - Exit")
        print("="*50 + "\n")
        
        while True:
            try:
                cmd = input(">>> ").strip().split()
                
                if not cmd:
                    continue
                
                if cmd[0] == 'quit':
                    break
                
                elif cmd[0] == 'play' and len(cmd) >= 3:
                    x, y = int(cmd[1]), int(cmd[2])
                    audio = self.play_area(x, y)
                    if len(audio) > 0:
                        # Save to temp file and play
                        self.audio_engine.save_audio(audio, 'temp_play.wav')
                        print("✅ Audio generated (saved to temp_play.wav)")
                
                elif cmd[0] == 'full':
                    audio = self.play_full()
                    if len(audio) > 0:
                        self.audio_engine.save_audio(audio, 'temp_full.wav')
                        print("✅ Full composition generated (saved to temp_full.wav)")
                
                elif cmd[0] == 'info':
                    self.print_info()
                
                elif cmd[0] == 'export' and len(cmd) >= 2:
                    self.export_audio(cmd[1])
                
                else:
                    print("❌ Unknown command")
                    
            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"❌ Error: {e}")


if __name__ == '__main__':
    import sys
    
    if len(sys.argv) > 1:
        # Load SIF file from command line
        player = SIFPlayer()
        if player.load(sys.argv[1]):
            player.print_info()
            player.interactive_mode()
    else:
        print("Usage: python sif_player.py <file.sif>")
        print("\nSIF Player - Interactive Synesthetic Image Player")
        print("Load .sif files and interact with audio-visual content")
