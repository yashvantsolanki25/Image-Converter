"""
Advanced SIF Viewer with Real-time Tracking and Talking Images
The ULTIMATE synesthetic experience!
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from PyQt6.QtWidgets import *
from PyQt6.QtCore import Qt, QTimer, pyqtSignal
from PyQt6.QtGui import QPixmap, QImage, QPainter, QPen, QColor
from PIL import Image
import numpy as np

from sif_player import SIFPlayer
from audio_engine.synesthetic_audio import SynestheticAudioEngine
from vision_engine.deep_semantic_analyzer import DeepSemanticAnalyzer
from realtime_tracker import RealtimeAudioTracker
from audio_engine.talking_image import TalkingImageEngine


class AdvancedInteractiveView(QGraphicsView):
    """Interactive view with real-time tracking"""
    
    position_changed = pyqtSignal(int, int)
    mouse_pressed = pyqtSignal(int, int)
    
    def __init__(self):
        super().__init__()
        self.scene = QGraphicsScene()
        self.setScene(self.scene)
        self.setRenderHint(QPainter.RenderHint.Antialiasing)
        self.pixmap_item = None
        self.tracking_enabled = False
        self.trail_points = []
        self.max_trail = 50
        
    def set_image(self, image: Image.Image):
        """Set image to display"""
        img_array = np.array(image.convert('RGBA'))
        h, w, ch = img_array.shape
        bytes_per_line = ch * w
        q_image = QImage(img_array.data, w, h, bytes_per_line, 
                        QImage.Format.Format_RGBA8888)
        pixmap = QPixmap.fromImage(q_image)
        
        self.scene.clear()
        self.pixmap_item = self.scene.addPixmap(pixmap)
        self.fitInView(self.pixmap_item, Qt.AspectRatioMode.KeepAspectRatio)
        self.trail_points = []
    
    def enable_tracking(self, enabled: bool):
        """Enable/disable mouse tracking"""
        self.tracking_enabled = enabled
        self.setMouseTracking(enabled)
        if not enabled:
            self.trail_points = []
            self._redraw_trail()
    
    def mouseMoveEvent(self, event):
        """Handle mouse movement"""
        if self.tracking_enabled and self.pixmap_item:
            scene_pos = self.mapToScene(event.pos())
            item_pos = self.pixmap_item.mapFromScene(scene_pos)
            x, y = int(item_pos.x()), int(item_pos.y())
            
            pixmap = self.pixmap_item.pixmap()
            if 0 <= x < pixmap.width() and 0 <= y < pixmap.height():
                self.position_changed.emit(x, y)
                
                # Add to trail
                self.trail_points.append((scene_pos.x(), scene_pos.y()))
                if len(self.trail_points) > self.max_trail:
                    self.trail_points.pop(0)
                
                self._redraw_trail()
        
        super().mouseMoveEvent(event)
    
    def mousePressEvent(self, event):
        """Handle mouse click"""
        if self.pixmap_item:
            scene_pos = self.mapToScene(event.pos())
            item_pos = self.pixmap_item.mapFromScene(scene_pos)
            x, y = int(item_pos.x()), int(item_pos.y())
            
            pixmap = self.pixmap_item.pixmap()
            if 0 <= x < pixmap.width() and 0 <= y < pixmap.height():
                self.mouse_pressed.emit(x, y)
                
                # Visual feedback
                pen = QPen(QColor(255, 255, 0, 200))
                pen.setWidth(3)
                self.scene.addEllipse(
                    scene_pos.x() - 10, scene_pos.y() - 10, 20, 20, pen
                )
        
        super().mousePressEvent(event)
    
    def _redraw_trail(self):
        """Redraw movement trail"""
        if len(self.trail_points) < 2:
            return
        
        # Draw trail
        pen = QPen(QColor(0, 255, 255, 100))
        pen.setWidth(2)
        
        for i in range(1, len(self.trail_points)):
            x1, y1 = self.trail_points[i-1]
            x2, y2 = self.trail_points[i]
            self.scene.addLine(x1, y1, x2, y2, pen)


class AdvancedSIFViewer(QMainWindow):
    """Advanced SIF Viewer with all features"""
    
    def __init__(self):
        super().__init__()
        self.player = SIFPlayer()
        self.audio_engine = SynestheticAudioEngine()
        self.deep_analyzer = DeepSemanticAnalyzer()
        self.talking_engine = TalkingImageEngine()
        self.realtime_tracker = None
        
        self.init_ui()
        
    def init_ui(self):
        """Initialize UI"""
        self.setWindowTitle("🎨🔊 Advanced Synesthetic Image Viewer")
        self.setGeometry(50, 50, 1400, 900)
        
        # Modern dark theme
        self.setStyleSheet("""
            QMainWindow { background-color: #1e1e1e; }
            QPushButton {
                background-color: #0078d4;
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 5px;
                font-size: 14px;
            }
            QPushButton:hover { background-color: #1084d8; }
            QPushButton:pressed { background-color: #006cbd; }
            QPushButton:checked {
                background-color: #00ff00;
                color: black;
            }
            QLabel { color: #ffffff; font-size: 14px; }
            QTextEdit {
                background-color: #252526;
                color: #cccccc;
                border: 1px solid #3d3d3d;
                border-radius: 5px;
                padding: 10px;
                font-family: 'Courier New';
            }
            QGroupBox {
                color: #ffffff;
                border: 2px solid #3d3d3d;
                border-radius: 5px;
                margin-top: 10px;
                padding-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
            }
        """)
        
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QHBoxLayout()
        central.setLayout(main_layout)
        
        # Left panel - Image
        left_panel = QVBoxLayout()
        
        self.image_view = AdvancedInteractiveView()
        self.image_view.position_changed.connect(self.on_position_changed)
        self.image_view.mouse_pressed.connect(self.on_mouse_pressed)
        left_panel.addWidget(self.image_view)
        
        # Controls
        controls = QHBoxLayout()
        
        self.btn_open = QPushButton("📂 Open SIF")
        self.btn_open.clicked.connect(self.open_sif)
        controls.addWidget(self.btn_open)
        
        self.btn_tracking = QPushButton("🎯 Real-time Tracking")
        self.btn_tracking.setCheckable(True)
        self.btn_tracking.clicked.connect(self.toggle_tracking)
        self.btn_tracking.setEnabled(False)
        controls.addWidget(self.btn_tracking)
        
        self.btn_talk = QPushButton("🗣️ Make It Talk")
        self.btn_talk.clicked.connect(self.make_image_talk)
        self.btn_talk.setEnabled(False)
        controls.addWidget(self.btn_talk)
        
        self.btn_export = QPushButton("💾 Export")
        self.btn_export.clicked.connect(self.export_audio)
        self.btn_export.setEnabled(False)
        controls.addWidget(self.btn_export)
        
        controls.addStretch()
        left_panel.addLayout(controls)
        
        main_layout.addLayout(left_panel, 3)
        
        # Right panel - Analysis
        right_panel = QVBoxLayout()
        
        # Title
        title = QLabel("🎨🔊 Advanced Synesthetic Viewer")
        title.setStyleSheet("font-size: 18px; font-weight: bold; padding: 10px;")
        right_panel.addWidget(title)
        
        # Real-time info
        realtime_group = QGroupBox("Real-time Analysis")
        realtime_layout = QVBoxLayout()
        
        self.realtime_text = QTextEdit()
        self.realtime_text.setReadOnly(True)
        self.realtime_text.setMaximumHeight(200)
        realtime_layout.addWidget(self.realtime_text)
        
        realtime_group.setLayout(realtime_layout)
        right_panel.addWidget(realtime_group)
        
        # Deep analysis
        analysis_group = QGroupBox("Deep Semantic Analysis")
        analysis_layout = QVBoxLayout()
        
        self.analysis_text = QTextEdit()
        self.analysis_text.setReadOnly(True)
        self.analysis_text.setMaximumHeight(250)
        analysis_layout.addWidget(self.analysis_text)
        
        analysis_group.setLayout(analysis_layout)
        right_panel.addWidget(analysis_group)
        
        # Activity log
        log_group = QGroupBox("Activity Log")
        log_layout = QVBoxLayout()
        
        self.log_text = QTextEdit()
        self.log_text.setReadOnly(True)
        log_layout.addWidget(self.log_text)
        
        log_group.setLayout(log_layout)
        right_panel.addWidget(log_group)
        
        main_layout.addLayout(right_panel, 1)
        
        # Initial message
        self.log("🚀 Advanced Synesthetic Viewer Ready!")
        self.log("Open a .sif file or regular image to begin...")
        
    def log(self, message: str):
        """Add to log"""
        self.log_text.append(f"• {message}")
    
    def open_sif(self):
        """Open SIF or regular image"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Open File", "",
            "All Supported (*.sif *.png *.jpg *.jpeg);;SIF Files (*.sif);;Images (*.png *.jpg *.jpeg)"
        )
        
        if file_path:
            if file_path.endswith('.sif'):
                self._load_sif(file_path)
            else:
                self._load_image(file_path)
    
    def _load_sif(self, path: str):
        """Load SIF file"""
        self.log(f"Loading SIF: {path}")
        
        if self.player.load(path):
            image = self.player.get_image()
            if image:
                self.image_view.set_image(image)
                self.log("✅ SIF loaded successfully")
                
                # Enable features
                self.btn_tracking.setEnabled(True)
                self.btn_talk.setEnabled(True)
                self.btn_export.setEnabled(True)
                
                # Initialize tracker
                self.realtime_tracker = RealtimeAudioTracker(
                    image, self.deep_analyzer, self.audio_engine
                )
        else:
            self.log("❌ Failed to load SIF")
    
    def _load_image(self, path: str):
        """Load regular image"""
        self.log(f"Loading image: {path}")
        
        try:
            image = Image.open(path)
            self.image_view.set_image(image)
            self.log("✅ Image loaded")
            
            # Enable features
            self.btn_tracking.setEnabled(True)
            self.btn_talk.setEnabled(True)
            
            # Initialize tracker
            self.realtime_tracker = RealtimeAudioTracker(
                image, self.deep_analyzer, self.audio_engine
            )
            
        except Exception as e:
            self.log(f"❌ Error: {e}")
    
    def toggle_tracking(self, checked: bool):
        """Toggle real-time tracking"""
        if checked:
            self.log("🎯 Real-time tracking ENABLED")
            self.log("Move your mouse over the image!")
            self.image_view.enable_tracking(True)
            
            if self.realtime_tracker:
                self.realtime_tracker.start_tracking(self._tracking_callback)
        else:
            self.log("⏹️  Real-time tracking DISABLED")
            self.image_view.enable_tracking(False)
            
            if self.realtime_tracker:
                self.realtime_tracker.stop_tracking()
    
    def on_position_changed(self, x: int, y: int):
        """Handle position change"""
        if self.realtime_tracker:
            self.realtime_tracker.update_position(x, y)
    
    def on_mouse_pressed(self, x: int, y: int):
        """Handle mouse click"""
        self.log(f"🔊 Click at ({x}, {y})")
        
        # Deep analysis
        if self.realtime_tracker:
            analysis = self.deep_analyzer.analyze_deeply(
                self.realtime_tracker.image, x, y
            )
            
            # Display analysis
            self._display_analysis(analysis, x, y)
            
            # Generate and play audio
            sound_profile = analysis['sound_profile']
            zone = {
                'base_frequency': sound_profile['base_frequency'],
                'harmonics': sound_profile.get('harmonics', []),
                'waveform': sound_profile.get('waveform', 'sine'),
                'envelope': sound_profile['envelope'],
                'effects': sound_profile.get('effects', []),
                'volume': sound_profile.get('volume', 0.8)
            }
            
            audio = self.audio_engine.generate_zone_audio(zone, 1.0)
            self.audio_engine.save_audio(audio, 'temp_click.wav')
            self.log("✅ Audio generated")
    
    def _tracking_callback(self, x: int, y: int, analysis: Dict, movement: Dict):
        """Callback for real-time tracking updates"""
        # Update real-time display
        info = f"""
🎯 Position: ({x}, {y})

🎨 Color: {analysis['analysis']['pixel']['color_name']}
🎭 Emotion: {analysis['analysis']['emotional']['primary_emotion']}
📊 Category: {analysis['analysis']['semantic']['primary_category']}

🏃 Speed: {movement['speed']:.1f} px/frame
↔️  Direction: {movement['direction']}
✋ Gesture: {movement['gesture']}
        """
        
        self.realtime_text.setText(info.strip())
    
    def _display_analysis(self, analysis: Dict, x: int, y: int):
        """Display deep analysis"""
        pixel = analysis['analysis']['pixel']
        texture = analysis['analysis']['texture']
        semantic = analysis['analysis']['semantic']
        emotional = analysis['analysis']['emotional']
        cultural = analysis['analysis']['cultural']
        position = analysis['analysis']['position']
        natural = analysis['analysis']['natural_sound']
        
        text = f"""
📍 Position: ({x}, {y})

🎨 COLOR ANALYSIS:
   Name: {pixel['color_name']}
   RGB: {pixel['rgb']}
   HSV: H={pixel['hsv'][0]:.0f}° S={pixel['hsv'][1]:.0f}% V={pixel['hsv'][2]:.0f}%
   Temperature: {pixel['temperature']}

🖼️  TEXTURE:
   Smoothness: {texture['smoothness']:.2f}
   Edge Density: {texture['edge_density']:.2f}
   Pattern: {texture['pattern']}
   Complexity: {texture['complexity']:.2f}

🧠 SEMANTIC:
   Category: {semantic['primary_category']}
   Confidence: {semantic['confidence']:.0%}

🎭 EMOTIONAL:
   Primary: {emotional['primary_emotion']}
   Intensity: {emotional['intensity']:.0%}
   Secondary: {', '.join(emotional['secondary_emotions'])}

🌍 CULTURAL:
   Universal: {', '.join(cultural.get('universal', []))}

📐 COMPOSITION:
   Vertical: {position['vertical_meaning']}
   Horizontal: {position['horizontal_meaning']}
   Golden Ratio: {'Yes' if position['on_golden_ratio'] else 'No'}

🔊 NATURAL SOUND:
   Type: {natural.get('type', 'N/A')}
   Description: {natural.get('description', 'N/A')}
        """
        
        self.analysis_text.setText(text.strip())
    
    def make_image_talk(self):
        """Generate talking description"""
        self.log("🗣️  Generating talking description...")
        
        if self.realtime_tracker:
            talking_data = self.talking_engine.generate_talking_image_audio(
                self.realtime_tracker.image,
                self.deep_analyzer,
                self.audio_engine,
                detail_level='medium'
            )
            
            # Display description
            self.analysis_text.setText(
                f"🗣️  TALKING IMAGE:\n\n{talking_data['text']}"
            )
            
            # Save audio
            self.audio_engine.save_audio(talking_data['audio'], 'talking_image.wav')
            self.log("✅ Talking audio saved to talking_image.wav")
            
            QMessageBox.information(
                self, "Talking Image",
                f"Description:\n\n{talking_data['text']}\n\n"
                "Audio saved to talking_image.wav"
            )
    
    def export_audio(self):
        """Export audio"""
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Export Audio", "synesthetic_audio.wav",
            "WAV Files (*.wav)"
        )
        
        if file_path:
            if self.player.loaded:
                self.player.export_audio(file_path, duration=10.0)
                self.log(f"✅ Exported to {file_path}")
            else:
                self.log("❌ No SIF file loaded")


def main():
    """Main entry point"""
    app = QApplication(sys.argv)
    app.setApplicationName("Advanced SIF Viewer")
    
    window = AdvancedSIFViewer()
    window.show()
    
    sys.exit(app.exec())


if __name__ == '__main__':
    main()
