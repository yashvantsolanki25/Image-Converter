"""
SIF Viewer GUI - Interactive viewer for Synesthetic Image Format
Click on image to hear the sound of that area!
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QPushButton, QLabel, QFileDialog,
                             QSlider, QTextEdit, QGraphicsView, QGraphicsScene,
                             QGraphicsPixmapItem)
from PyQt6.QtCore import Qt, QPointF, pyqtSignal
from PyQt6.QtGui import QPixmap, QImage, QPainter, QPen, QColor
from PIL import Image
import numpy as np

from sif_player import SIFPlayer
from audio_engine.synesthetic_audio import SynestheticAudioEngine


class InteractiveImageView(QGraphicsView):
    """Interactive image view that emits click coordinates"""
    
    clicked = pyqtSignal(int, int)
    
    def __init__(self):
        super().__init__()
        self.scene = QGraphicsScene()
        self.setScene(self.scene)
        self.setRenderHint(QPainter.RenderHint.Antialiasing)
        self.pixmap_item = None
        
    def set_image(self, image: Image.Image):
        """Set image to display"""
        # Convert PIL to QPixmap
        img_array = np.array(image.convert('RGBA'))
        h, w, ch = img_array.shape
        bytes_per_line = ch * w
        q_image = QImage(img_array.data, w, h, bytes_per_line, 
                        QImage.Format.Format_RGBA8888)
        pixmap = QPixmap.fromImage(q_image)
        
        # Clear scene and add pixmap
        self.scene.clear()
        self.pixmap_item = self.scene.addPixmap(pixmap)
        self.fitInView(self.pixmap_item, Qt.AspectRatioMode.KeepAspectRatio)
    
    def mousePressEvent(self, event):
        """Handle mouse click"""
        if self.pixmap_item:
            # Get scene coordinates
            scene_pos = self.mapToScene(event.pos())
            
            # Get image coordinates
            item_pos = self.pixmap_item.mapFromScene(scene_pos)
            x, y = int(item_pos.x()), int(item_pos.y())
            
            # Check bounds
            pixmap = self.pixmap_item.pixmap()
            if 0 <= x < pixmap.width() and 0 <= y < pixmap.height():
                self.clicked.emit(x, y)
                
                # Visual feedback - draw circle
                pen = QPen(QColor(255, 255, 0, 200))
                pen.setWidth(3)
                self.scene.addEllipse(
                    scene_pos.x() - 10, scene_pos.y() - 10, 20, 20,
                    pen
                )
        
        super().mousePressEvent(event)


class SIFViewerGUI(QMainWindow):
    """Main GUI for SIF Viewer"""
    
    def __init__(self):
        super().__init__()
        self.player = SIFPlayer()
        self.audio_engine = SynestheticAudioEngine()
        self.current_audio = None
        
        self.init_ui()
        
    def init_ui(self):
        """Initialize user interface"""
        self.setWindowTitle("🎨🔊 Synesthetic Image Viewer")
        self.setGeometry(100, 100, 1200, 800)
        
        # Apply modern dark theme
        self.setStyleSheet("""
            QMainWindow {
                background-color: #1e1e1e;
            }
            QPushButton {
                background-color: #0078d4;
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 5px;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #1084d8;
            }
            QPushButton:pressed {
                background-color: #006cbd;
            }
            QLabel {
                color: #ffffff;
                font-size: 14px;
            }
            QTextEdit {
                background-color: #252526;
                color: #cccccc;
                border: 1px solid #3d3d3d;
                border-radius: 5px;
                padding: 10px;
                font-family: 'Courier New';
            }
            QSlider::groove:horizontal {
                background: #3d3d3d;
                height: 8px;
                border-radius: 4px;
            }
            QSlider::handle:horizontal {
                background: #0078d4;
                width: 18px;
                margin: -5px 0;
                border-radius: 9px;
            }
        """)
        
        # Central widget
        central = QWidget()
        self.setCentralWidget(central)
        
        # Main layout
        main_layout = QHBoxLayout()
        central.setLayout(main_layout)
        
        # Left panel - Image viewer
        left_panel = QVBoxLayout()
        
        # Image view
        self.image_view = InteractiveImageView()
        self.image_view.clicked.connect(self.on_image_clicked)
        left_panel.addWidget(self.image_view)
        
        # Controls
        controls = QHBoxLayout()
        
        self.btn_open = QPushButton("📂 Open SIF")
        self.btn_open.clicked.connect(self.open_sif)
        controls.addWidget(self.btn_open)
        
        self.btn_play_full = QPushButton("🎵 Play Full")
        self.btn_play_full.clicked.connect(self.play_full)
        self.btn_play_full.setEnabled(False)
        controls.addWidget(self.btn_play_full)
        
        self.btn_export = QPushButton("💾 Export Audio")
        self.btn_export.clicked.connect(self.export_audio)
        self.btn_export.setEnabled(False)
        controls.addWidget(self.btn_export)
        
        controls.addStretch()
        
        left_panel.addLayout(controls)
        
        # Duration slider
        duration_layout = QHBoxLayout()
        duration_layout.addWidget(QLabel("Duration:"))
        self.duration_slider = QSlider(Qt.Orientation.Horizontal)
        self.duration_slider.setMinimum(1)
        self.duration_slider.setMaximum(10)
        self.duration_slider.setValue(2)
        self.duration_slider.setTickPosition(QSlider.TickPosition.TicksBelow)
        self.duration_slider.setTickInterval(1)
        duration_layout.addWidget(self.duration_slider)
        self.duration_label = QLabel("2s")
        self.duration_slider.valueChanged.connect(
            lambda v: self.duration_label.setText(f"{v}s")
        )
        duration_layout.addWidget(self.duration_label)
        left_panel.addLayout(duration_layout)
        
        main_layout.addLayout(left_panel, 3)
        
        # Right panel - Info and logs
        right_panel = QVBoxLayout()
        
        # Title
        title = QLabel("🎨🔊 Synesthetic Image Format")
        title.setStyleSheet("font-size: 18px; font-weight: bold; padding: 10px;")
        right_panel.addWidget(title)
        
        # Instructions
        instructions = QLabel(
            "Click anywhere on the image to hear its sound!\n\n"
            "• Different colors = different frequencies\n"
            "• Different areas = different tones\n"
            "• Emotions = musical qualities"
        )
        instructions.setWordWrap(True)
        instructions.setStyleSheet("padding: 10px; background-color: #252526; border-radius: 5px;")
        right_panel.addWidget(instructions)
        
        # Info display
        self.info_text = QTextEdit()
        self.info_text.setReadOnly(True)
        self.info_text.setMaximumHeight(200)
        right_panel.addWidget(self.info_text)
        
        # Log display
        log_label = QLabel("📋 Activity Log:")
        right_panel.addWidget(log_label)
        
        self.log_text = QTextEdit()
        self.log_text.setReadOnly(True)
        right_panel.addWidget(self.log_text)
        
        main_layout.addLayout(right_panel, 1)
        
        # Initial message
        self.log("Welcome to Synesthetic Image Viewer!")
        self.log("Open a .sif file to begin...")
        
    def log(self, message: str):
        """Add message to log"""
        self.log_text.append(f"• {message}")
        
    def open_sif(self):
        """Open SIF file"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Open SIF File", "", "SIF Files (*.sif);;All Files (*)"
        )
        
        if file_path:
            self.log(f"Loading {file_path}...")
            
            if self.player.load(file_path):
                # Display image
                image = self.player.get_image()
                if image:
                    self.image_view.set_image(image)
                    self.log("✅ Image loaded")
                
                # Display info
                info = self.player.get_info()
                info_text = f"""
📊 FILE INFORMATION

🖼️  Size: {info['image_size']}
🎵 Audio Zones: {info['num_zones']}
🧠 Objects: {info['num_objects']}
🎭 Mood: {info['scene_mood']}

Click on the image to hear different areas!
                """
                self.info_text.setText(info_text)
                
                # Enable buttons
                self.btn_play_full.setEnabled(True)
                self.btn_export.setEnabled(True)
                
                self.log("✅ SIF file loaded successfully!")
                self.log("👆 Click on the image to hear sounds!")
            else:
                self.log("❌ Failed to load SIF file")
    
    def on_image_clicked(self, x: int, y: int):
        """Handle image click"""
        self.log(f"🔊 Playing sound at ({x}, {y})...")
        
        duration = self.duration_slider.value()
        audio = self.player.play_area(x, y, duration)
        
        if len(audio) > 0:
            # Save to temp file
            temp_file = "temp_click.wav"
            self.audio_engine.save_audio(audio, temp_file)
            self.log(f"✅ Generated {duration}s audio (saved to {temp_file})")
            
            # Try to play (platform-dependent)
            self.try_play_audio(temp_file)
        else:
            self.log("❌ No audio generated")
    
    def play_full(self):
        """Play full composition"""
        self.log("🎵 Generating full composition...")
        
        duration = self.duration_slider.value() * 2  # Longer for full
        audio = self.player.play_full(duration)
        
        if len(audio) > 0:
            temp_file = "temp_full.wav"
            self.audio_engine.save_audio(audio, temp_file)
            self.log(f"✅ Generated {duration}s composition (saved to {temp_file})")
            
            # Try to play
            self.try_play_audio(temp_file)
        else:
            self.log("❌ Failed to generate composition")
    
    def export_audio(self):
        """Export audio to file"""
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Export Audio", "synesthetic_audio.wav", 
            "WAV Files (*.wav);;All Files (*)"
        )
        
        if file_path:
            self.log(f"💾 Exporting to {file_path}...")
            duration = self.duration_slider.value() * 3  # Even longer for export
            self.player.export_audio(file_path, duration)
            self.log(f"✅ Exported {duration}s audio!")
    
    def try_play_audio(self, file_path: str):
        """Try to play audio file (platform-dependent)"""
        import platform
        import subprocess
        
        try:
            system = platform.system()
            if system == 'Linux':
                # Try multiple players
                for player in ['aplay', 'paplay', 'ffplay']:
                    try:
                        subprocess.Popen([player, file_path], 
                                       stdout=subprocess.DEVNULL,
                                       stderr=subprocess.DEVNULL)
                        self.log(f"🔊 Playing with {player}...")
                        return
                    except FileNotFoundError:
                        continue
                self.log("ℹ️  Audio saved (no player found)")
            elif system == 'Darwin':  # macOS
                subprocess.Popen(['afplay', file_path])
                self.log("🔊 Playing...")
            elif system == 'Windows':
                import winsound
                winsound.PlaySound(file_path, winsound.SND_FILENAME)
                self.log("🔊 Playing...")
        except Exception as e:
            self.log(f"ℹ️  Audio saved (playback error: {e})")


def main():
    """Main entry point"""
    app = QApplication(sys.argv)
    
    # Set application info
    app.setApplicationName("SIF Viewer")
    app.setOrganizationName("ImageStudioPro")
    
    # Create and show window
    window = SIFViewerGUI()
    window.show()
    
    sys.exit(app.exec())


if __name__ == '__main__':
    main()
