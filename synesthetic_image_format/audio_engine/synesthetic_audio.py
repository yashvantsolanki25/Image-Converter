"""
Synesthetic Audio Engine - Generate audio from visual data
Real-time audio synthesis optimized for CPU
"""

import numpy as np
from typing import Dict, List, Tuple, Optional
import wave
import struct


class SynestheticAudioEngine:
    """Generate audio from visual information in real-time"""
    
    def __init__(self, sample_rate: int = 44100):
        self.sample_rate = sample_rate
        self.current_sounds = []
        
    def generate_zone_audio(self, zone: Dict, duration: float = 1.0) -> np.ndarray:
        """
        Generate audio for a specific zone
        
        Args:
            zone: Audio zone data with frequency, waveform, envelope
            duration: Duration in seconds
            
        Returns:
            Audio samples as numpy array
        """
        samples = int(self.sample_rate * duration)
        t = np.linspace(0, duration, samples, False)
        
        # Generate base waveform
        base_freq = zone['base_frequency']
        waveform_type = zone['waveform']
        
        audio = self._generate_waveform(t, base_freq, waveform_type)
        
        # Add harmonics
        for harmonic_freq in zone.get('harmonics', []):
            harmonic = self._generate_waveform(t, harmonic_freq, waveform_type)
            audio += harmonic * 0.3  # Quieter harmonics
        
        # Apply envelope
        envelope = zone.get('envelope', {})
        audio = self._apply_envelope(audio, envelope, duration)
        
        # Apply effects
        for effect in zone.get('effects', []):
            audio = self._apply_effect(audio, effect)
        
        # Apply volume
        volume = zone.get('volume', 0.8)
        audio *= volume
        
        # Normalize
        audio = self._normalize(audio)
        
        return audio
    
    def _generate_waveform(self, t: np.ndarray, frequency: float, 
                          waveform_type: str) -> np.ndarray:
        """Generate different waveform types"""
        if waveform_type == 'sine':
            return np.sin(2 * np.pi * frequency * t)
        
        elif waveform_type == 'square':
            return np.sign(np.sin(2 * np.pi * frequency * t))
        
        elif waveform_type == 'triangle':
            return 2 * np.abs(2 * (t * frequency - np.floor(t * frequency + 0.5))) - 1
        
        elif waveform_type == 'sawtooth':
            return 2 * (t * frequency - np.floor(t * frequency + 0.5))
        
        else:  # Default to sine
            return np.sin(2 * np.pi * frequency * t)
    
    def _apply_envelope(self, audio: np.ndarray, envelope: Dict, 
                       duration: float) -> np.ndarray:
        """Apply ADSR envelope"""
        attack = envelope.get('attack', 0.1)
        decay = envelope.get('decay', 0.2)
        sustain = envelope.get('sustain', 0.7)
        release = envelope.get('release', 0.3)
        
        samples = len(audio)
        envelope_curve = np.ones(samples)
        
        # Attack
        attack_samples = int(attack * self.sample_rate)
        if attack_samples > 0:
            envelope_curve[:attack_samples] = np.linspace(0, 1, attack_samples)
        
        # Decay
        decay_samples = int(decay * self.sample_rate)
        decay_start = attack_samples
        decay_end = decay_start + decay_samples
        if decay_samples > 0 and decay_end < samples:
            envelope_curve[decay_start:decay_end] = np.linspace(1, sustain, decay_samples)
        
        # Sustain (constant level)
        sustain_start = decay_end
        release_samples = int(release * self.sample_rate)
        sustain_end = samples - release_samples
        if sustain_end > sustain_start:
            envelope_curve[sustain_start:sustain_end] = sustain
        
        # Release
        if release_samples > 0:
            envelope_curve[-release_samples:] = np.linspace(sustain, 0, release_samples)
        
        return audio * envelope_curve
    
    def _apply_effect(self, audio: np.ndarray, effect: str) -> np.ndarray:
        """Apply audio effects"""
        if effect == 'reverb':
            return self._apply_reverb(audio)
        elif effect == 'chorus':
            return self._apply_chorus(audio)
        elif effect == 'delay':
            return self._apply_delay(audio)
        else:
            return audio
    
    def _apply_reverb(self, audio: np.ndarray, decay: float = 0.5) -> np.ndarray:
        """Simple reverb effect"""
        delay_samples = int(0.05 * self.sample_rate)  # 50ms delay
        reverb = np.zeros_like(audio)
        
        # Multiple delayed copies
        for i in range(5):
            delay = delay_samples * (i + 1)
            if delay < len(audio):
                reverb[delay:] += audio[:-delay] * (decay ** (i + 1))
        
        return audio + reverb * 0.3
    
    def _apply_chorus(self, audio: np.ndarray) -> np.ndarray:
        """Simple chorus effect"""
        delay_samples = int(0.02 * self.sample_rate)  # 20ms delay
        chorus = np.zeros_like(audio)
        
        if delay_samples < len(audio):
            chorus[delay_samples:] = audio[:-delay_samples]
        
        return (audio + chorus * 0.5) / 1.5
    
    def _apply_delay(self, audio: np.ndarray, delay_time: float = 0.3) -> np.ndarray:
        """Simple delay effect"""
        delay_samples = int(delay_time * self.sample_rate)
        delayed = np.zeros_like(audio)
        
        if delay_samples < len(audio):
            delayed[delay_samples:] = audio[:-delay_samples] * 0.5
        
        return audio + delayed
    
    def _normalize(self, audio: np.ndarray) -> np.ndarray:
        """Normalize audio to prevent clipping"""
        max_val = np.abs(audio).max()
        if max_val > 0:
            return audio / max_val * 0.9  # Leave headroom
        return audio
    
    def color_to_audio(self, rgb: Tuple[int, int, int], 
                      duration: float = 0.5) -> np.ndarray:
        """
        Convert RGB color directly to audio
        
        Args:
            rgb: RGB color tuple (0-255)
            duration: Duration in seconds
            
        Returns:
            Audio samples
        """
        import colorsys
        
        # Convert to HSV
        r, g, b = [x / 255.0 for x in rgb]
        h, s, v = colorsys.rgb_to_hsv(r, g, b)
        
        # Map to audio parameters
        frequency = 261.63 * (2 ** h)  # C4 to C5
        volume = v  # Brightness = volume
        
        # Saturation affects waveform
        if s < 0.3:
            waveform = 'sine'  # Pure
        elif s < 0.7:
            waveform = 'triangle'  # Balanced
        else:
            waveform = 'square'  # Rich
        
        # Generate
        samples = int(self.sample_rate * duration)
        t = np.linspace(0, duration, samples, False)
        audio = self._generate_waveform(t, frequency, waveform)
        
        # Apply volume
        audio *= volume
        
        # Fade in/out
        fade_samples = int(0.05 * self.sample_rate)
        audio[:fade_samples] *= np.linspace(0, 1, fade_samples)
        audio[-fade_samples:] *= np.linspace(1, 0, fade_samples)
        
        return self._normalize(audio)
    
    def emotion_to_audio(self, emotion: str, duration: float = 2.0) -> np.ndarray:
        """
        Convert emotion to audio
        
        Args:
            emotion: Emotion name (happy, sad, angry, etc.)
            duration: Duration in seconds
            
        Returns:
            Audio samples
        """
        emotion_map = {
            'happy': {'freq': 440, 'waveform': 'sine', 'tempo': 'fast'},
            'sad': {'freq': 220, 'waveform': 'sine', 'tempo': 'slow'},
            'angry': {'freq': 330, 'waveform': 'square', 'tempo': 'fast'},
            'peaceful': {'freq': 261.63, 'waveform': 'sine', 'tempo': 'slow'},
            'excited': {'freq': 523.25, 'waveform': 'triangle', 'tempo': 'fast'},
            'calm': {'freq': 196, 'waveform': 'sine', 'tempo': 'slow'},
            'mysterious': {'freq': 293.66, 'waveform': 'triangle', 'tempo': 'medium'},
            'romantic': {'freq': 349.23, 'waveform': 'sine', 'tempo': 'medium'}
        }
        
        params = emotion_map.get(emotion.lower(), emotion_map['peaceful'])
        
        samples = int(self.sample_rate * duration)
        t = np.linspace(0, duration, samples, False)
        
        # Generate base tone
        audio = self._generate_waveform(t, params['freq'], params['waveform'])
        
        # Add character based on tempo
        if params['tempo'] == 'fast':
            # Add tremolo
            tremolo = 1 + 0.3 * np.sin(2 * np.pi * 5 * t)
            audio *= tremolo
        elif params['tempo'] == 'slow':
            # Add slow vibrato
            vibrato_freq = params['freq'] * (1 + 0.02 * np.sin(2 * np.pi * 3 * t))
            audio = self._generate_waveform(t, vibrato_freq, params['waveform'])
        
        # Apply envelope
        envelope = {
            'attack': 0.2,
            'decay': 0.3,
            'sustain': 0.6,
            'release': 0.5
        }
        audio = self._apply_envelope(audio, envelope, duration)
        
        return self._normalize(audio)
    
    def save_audio(self, audio: np.ndarray, filename: str):
        """Save audio to WAV file"""
        # Convert to 16-bit PCM
        audio_int = (audio * 32767).astype(np.int16)
        
        with wave.open(filename, 'w') as wav_file:
            wav_file.setnchannels(1)  # Mono
            wav_file.setsampwidth(2)  # 16-bit
            wav_file.setframerate(self.sample_rate)
            wav_file.writeframes(audio_int.tobytes())
    
    def mix_zones(self, zone_audios: List[np.ndarray]) -> np.ndarray:
        """Mix multiple zone audios together"""
        if not zone_audios:
            return np.array([])
        
        # Find max length
        max_len = max(len(audio) for audio in zone_audios)
        
        # Pad all to same length
        padded = []
        for audio in zone_audios:
            if len(audio) < max_len:
                padded.append(np.pad(audio, (0, max_len - len(audio))))
            else:
                padded.append(audio)
        
        # Mix
        mixed = np.sum(padded, axis=0) / len(padded)
        
        return self._normalize(mixed)
    
    def generate_full_composition(self, audio_data: Dict, 
                                 duration: float = 10.0) -> np.ndarray:
        """
        Generate full audio composition from all zones
        
        Args:
            audio_data: Complete audio data from SIF
            duration: Total duration
            
        Returns:
            Complete audio composition
        """
        zones = audio_data['zones']
        
        # Generate audio for each zone
        zone_audios = []
        for zone in zones:
            # Stagger start times based on zone position
            zone_duration = duration / len(zones)
            audio = self.generate_zone_audio(zone, zone_duration)
            zone_audios.append(audio)
        
        # Mix all zones
        composition = self.mix_zones(zone_audios)
        
        return composition


# Global instance
audio_engine = SynestheticAudioEngine()


if __name__ == '__main__':
    # Test
    engine = SynestheticAudioEngine()
    
    # Test color to audio
    print("Testing color to audio...")
    red_audio = engine.color_to_audio((255, 0, 0), duration=1.0)
    engine.save_audio(red_audio, 'test_red.wav')
    print("✅ Saved test_red.wav")
    
    # Test emotion to audio
    print("Testing emotion to audio...")
    happy_audio = engine.emotion_to_audio('happy', duration=2.0)
    engine.save_audio(happy_audio, 'test_happy.wav')
    print("✅ Saved test_happy.wav")
    
    print("🎵 Audio engine ready!")
