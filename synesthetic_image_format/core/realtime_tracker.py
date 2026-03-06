"""
Real-time Finger/Mouse Tracking with Dynamic Audio
Sound changes as you move across the image!
"""

import numpy as np
from PIL import Image
from typing import Dict, List, Tuple, Optional, Callable
import time
import threading
import queue


class RealtimeAudioTracker:
    """
    Track finger/mouse movement and generate dynamic audio in real-time
    """
    
    def __init__(self, image: Image.Image, analyzer, audio_engine):
        self.image = image
        self.analyzer = analyzer
        self.audio_engine = audio_engine
        
        # Tracking state
        self.current_pos = (0, 0)
        self.previous_pos = (0, 0)
        self.is_tracking = False
        self.tracking_thread = None
        
        # Audio state
        self.current_audio = None
        self.audio_queue = queue.Queue(maxsize=10)
        self.playback_thread = None
        
        # Movement history for gesture detection
        self.movement_history = []
        self.max_history = 50
        
        # Performance optimization
        self.last_update_time = 0
        self.update_interval = 0.05  # 50ms = 20 updates/second
        
    def start_tracking(self, callback: Optional[Callable] = None):
        """Start real-time tracking"""
        self.is_tracking = True
        
        # Start tracking thread
        self.tracking_thread = threading.Thread(
            target=self._tracking_loop,
            args=(callback,),
            daemon=True
        )
        self.tracking_thread.start()
        
        # Start playback thread
        self.playback_thread = threading.Thread(
            target=self._playback_loop,
            daemon=True
        )
        self.playback_thread.start()
        
        print("🎵 Real-time tracking started!")
    
    def stop_tracking(self):
        """Stop tracking"""
        self.is_tracking = False
        if self.tracking_thread:
            self.tracking_thread.join(timeout=1.0)
        if self.playback_thread:
            self.playback_thread.join(timeout=1.0)
        print("⏹️  Tracking stopped")
    
    def update_position(self, x: int, y: int):
        """Update current position"""
        self.previous_pos = self.current_pos
        self.current_pos = (x, y)
        
        # Add to history
        self.movement_history.append({
            'pos': (x, y),
            'time': time.time()
        })
        
        # Trim history
        if len(self.movement_history) > self.max_history:
            self.movement_history.pop(0)
    
    def _tracking_loop(self, callback):
        """Main tracking loop"""
        while self.is_tracking:
            current_time = time.time()
            
            # Throttle updates
            if current_time - self.last_update_time < self.update_interval:
                time.sleep(0.01)
                continue
            
            self.last_update_time = current_time
            
            # Analyze current position
            x, y = self.current_pos
            
            # Check bounds
            if not (0 <= x < self.image.width and 0 <= y < self.image.height):
                continue
            
            # Deep analysis
            analysis = self.analyzer.analyze_deeply(self.image, x, y)
            
            # Detect movement pattern
            movement = self._analyze_movement()
            
            # Generate audio based on analysis + movement
            audio_params = self._create_dynamic_audio_params(
                analysis, movement
            )
            
            # Queue audio generation
            try:
                self.audio_queue.put_nowait(audio_params)
            except queue.Full:
                pass  # Skip if queue full
            
            # Callback for UI updates
            if callback:
                callback(x, y, analysis, movement)
    
    def _playback_loop(self):
        """Audio playback loop"""
        while self.is_tracking:
            try:
                # Get audio params from queue
                params = self.audio_queue.get(timeout=0.1)
                
                # Generate audio
                audio = self._generate_audio(params)
                
                # Play audio (save to temp file for now)
                if len(audio) > 0:
                    self.audio_engine.save_audio(audio, 'temp_realtime.wav')
                    # In production: use real-time audio library like sounddevice
                
            except queue.Empty:
                continue
            except Exception as e:
                print(f"Audio error: {e}")
    
    def _analyze_movement(self) -> Dict:
        """Analyze movement pattern"""
        if len(self.movement_history) < 2:
            return {
                'speed': 0,
                'direction': 'none',
                'gesture': 'static',
                'smoothness': 1.0
            }
        
        # Calculate speed
        recent = self.movement_history[-10:]
        if len(recent) < 2:
            return {'speed': 0, 'direction': 'none', 'gesture': 'static', 'smoothness': 1.0}
        
        distances = []
        for i in range(1, len(recent)):
            dx = recent[i]['pos'][0] - recent[i-1]['pos'][0]
            dy = recent[i]['pos'][1] - recent[i-1]['pos'][1]
            dist = np.sqrt(dx**2 + dy**2)
            distances.append(dist)
        
        avg_speed = np.mean(distances) if distances else 0
        
        # Calculate direction
        dx_total = recent[-1]['pos'][0] - recent[0]['pos'][0]
        dy_total = recent[-1]['pos'][1] - recent[0]['pos'][1]
        
        if abs(dx_total) > abs(dy_total):
            direction = 'horizontal'
        else:
            direction = 'vertical'
        
        # Detect gestures
        gesture = self._detect_gesture(recent)
        
        # Calculate smoothness
        smoothness = 1.0 / (1.0 + np.std(distances)) if distances else 1.0
        
        return {
            'speed': avg_speed,
            'direction': direction,
            'gesture': gesture,
            'smoothness': smoothness,
            'velocity': (dx_total, dy_total)
        }
    
    def _detect_gesture(self, history: List[Dict]) -> str:
        """Detect gesture patterns"""
        if len(history) < 5:
            return 'static'
        
        # Get positions
        positions = [h['pos'] for h in history]
        
        # Check for circular motion
        if self._is_circular(positions):
            return 'circular'
        
        # Check for zigzag
        if self._is_zigzag(positions):
            return 'zigzag'
        
        # Check for straight line
        if self._is_straight(positions):
            return 'straight'
        
        return 'freeform'
    
    def _is_circular(self, positions: List[Tuple]) -> bool:
        """Check if movement is circular"""
        if len(positions) < 10:
            return False
        
        # Calculate center
        xs = [p[0] for p in positions]
        ys = [p[1] for p in positions]
        center_x = np.mean(xs)
        center_y = np.mean(ys)
        
        # Calculate distances from center
        distances = [np.sqrt((x - center_x)**2 + (y - center_y)**2) 
                    for x, y in positions]
        
        # Check if distances are relatively constant
        std_dev = np.std(distances)
        mean_dist = np.mean(distances)
        
        return std_dev / mean_dist < 0.3 if mean_dist > 0 else False
    
    def _is_zigzag(self, positions: List[Tuple]) -> bool:
        """Check if movement is zigzag"""
        if len(positions) < 6:
            return False
        
        # Check for direction changes
        direction_changes = 0
        for i in range(2, len(positions)):
            dx1 = positions[i-1][0] - positions[i-2][0]
            dx2 = positions[i][0] - positions[i-1][0]
            
            if dx1 * dx2 < 0:  # Sign change
                direction_changes += 1
        
        return direction_changes >= 3
    
    def _is_straight(self, positions: List[Tuple]) -> bool:
        """Check if movement is straight"""
        if len(positions) < 3:
            return False
        
        # Calculate line fit
        xs = np.array([p[0] for p in positions])
        ys = np.array([p[1] for p in positions])
        
        # Linear regression
        if len(xs) > 1:
            coeffs = np.polyfit(xs, ys, 1)
            fitted = np.polyval(coeffs, xs)
            residuals = ys - fitted
            r_squared = 1 - (np.sum(residuals**2) / np.sum((ys - np.mean(ys))**2))
            
            return r_squared > 0.9
        
        return False
    
    def _create_dynamic_audio_params(self, analysis: Dict, movement: Dict) -> Dict:
        """Create audio parameters from analysis and movement"""
        sound_profile = analysis['sound_profile']
        
        # Modify based on movement
        params = sound_profile.copy()
        
        # Speed affects tempo/rhythm
        speed_factor = min(movement['speed'] / 10.0, 2.0)
        params['tempo_multiplier'] = 1.0 + speed_factor
        
        # Direction affects stereo panning
        if movement['direction'] == 'horizontal':
            # Pan based on velocity
            vx = movement['velocity'][0]
            params['pan'] = np.clip(vx / 100.0, -1.0, 1.0)
        
        # Gesture affects modulation
        if movement['gesture'] == 'circular':
            params['modulation'] = 'vibrato'
        elif movement['gesture'] == 'zigzag':
            params['modulation'] = 'tremolo'
        elif movement['gesture'] == 'straight':
            params['modulation'] = 'none'
        else:
            params['modulation'] = 'subtle'
        
        # Smoothness affects envelope
        params['envelope']['attack'] *= movement['smoothness']
        params['envelope']['release'] *= movement['smoothness']
        
        return params
    
    def _generate_audio(self, params: Dict) -> np.ndarray:
        """Generate audio from parameters"""
        # Short duration for real-time
        duration = 0.1  # 100ms
        
        # Create zone-like structure for audio engine
        zone = {
            'base_frequency': params['base_frequency'],
            'harmonics': params.get('harmonics', []),
            'waveform': params.get('waveform', 'sine'),
            'envelope': params['envelope'],
            'effects': params.get('effects', []),
            'volume': params.get('volume', 0.8)
        }
        
        # Generate
        audio = self.audio_engine.generate_zone_audio(zone, duration)
        
        # Apply modulation
        if params.get('modulation') == 'vibrato':
            audio = self._apply_vibrato(audio, rate=5.0)
        elif params.get('modulation') == 'tremolo':
            audio = self._apply_tremolo(audio, rate=8.0)
        
        return audio
    
    def _apply_vibrato(self, audio: np.ndarray, rate: float = 5.0) -> np.ndarray:
        """Apply vibrato effect"""
        t = np.linspace(0, len(audio) / self.audio_engine.sample_rate, len(audio))
        vibrato = 1.0 + 0.02 * np.sin(2 * np.pi * rate * t)
        return audio * vibrato
    
    def _apply_tremolo(self, audio: np.ndarray, rate: float = 8.0) -> np.ndarray:
        """Apply tremolo effect"""
        t = np.linspace(0, len(audio) / self.audio_engine.sample_rate, len(audio))
        tremolo = 0.5 + 0.5 * np.sin(2 * np.pi * rate * t)
        return audio * tremolo
    
    def get_movement_stats(self) -> Dict:
        """Get statistics about movement"""
        if not self.movement_history:
            return {}
        
        total_distance = 0
        for i in range(1, len(self.movement_history)):
            dx = self.movement_history[i]['pos'][0] - self.movement_history[i-1]['pos'][0]
            dy = self.movement_history[i]['pos'][1] - self.movement_history[i-1]['pos'][1]
            total_distance += np.sqrt(dx**2 + dy**2)
        
        duration = (self.movement_history[-1]['time'] - 
                   self.movement_history[0]['time'])
        
        return {
            'total_distance': total_distance,
            'duration': duration,
            'avg_speed': total_distance / duration if duration > 0 else 0,
            'num_points': len(self.movement_history)
        }


if __name__ == '__main__':
    print("🎯 Real-time Audio Tracker initialized")
    print("Ready for finger/mouse tracking with dynamic audio!")
