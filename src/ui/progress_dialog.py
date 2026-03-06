"""
Progress Dialog - Show detailed research progress
Modern, animated design for Gen AI app
"""

from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QLabel, QProgressBar, 
                             QTextEdit, QPushButton, QHBoxLayout, QFrame)
from PyQt6.QtCore import Qt, QTimer, QPropertyAnimation, QEasingCurve
from PyQt6.QtGui import QFont


class ResearchProgressDialog(QDialog):
    """Beautiful progress dialog showing research steps"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("🔬 Research in Progress")
        self.resize(700, 500)
        self.setModal(True)
        
        self.steps = []
        self.current_step = 0
        self.total_steps = 10
        
        # Modern styling
        self.setStyleSheet("""
            QDialog {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #0f0c29, stop:0.5 #302b63, stop:1 #24243e);
            }
            QLabel {
                color: #e0e0e0;
            }
            QProgressBar {
                border: 2px solid #3a3a5e;
                border-radius: 8px;
                background-color: #2a2a3e;
                text-align: center;
                color: white;
                font-size: 12pt;
                font-weight: bold;
                height: 30px;
            }
            QProgressBar::chunk {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #00d2ff, stop:1 #3a7bd5);
                border-radius: 6px;
            }
            QTextEdit {
                background-color: #1a1a2e;
                color: #e0e0e0;
                border: 2px solid #3a3a5e;
                border-radius: 8px;
                padding: 10px;
                font-family: 'Courier New', monospace;
                font-size: 10pt;
            }
            QPushButton {
                background-color: #d32f2f;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 10px 20px;
                font-size: 11pt;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #f44336;
            }
            QFrame {
                background: rgba(42, 42, 62, 0.5);
                border: 2px solid #3a3a5e;
                border-radius: 10px;
                padding: 15px;
            }
        """)
        
        self._setup_ui()
    
    def _setup_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Header frame
        header_frame = QFrame()
        header_layout = QVBoxLayout()
        
        # Title with animation
        self.title_label = QLabel("🧠 Intelligent Agent Working...")
        title_font = QFont()
        title_font.setPointSize(16)
        title_font.setBold(True)
        self.title_label.setFont(title_font)
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title_label.setStyleSheet("color: #00d2ff;")
        header_layout.addWidget(self.title_label)
        
        # Current step
        self.step_label = QLabel("Initializing...")
        step_font = QFont()
        step_font.setPointSize(12)
        self.step_label.setFont(step_font)
        self.step_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.step_label.setStyleSheet("color: #bbdefb;")
        header_layout.addWidget(self.step_label)
        
        header_frame.setLayout(header_layout)
        layout.addWidget(header_frame)
        
        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setMinimum(0)
        self.progress_bar.setMaximum(100)
        self.progress_bar.setValue(0)
        self.progress_bar.setTextVisible(True)
        self.progress_bar.setFormat("%p% Complete")
        layout.addWidget(self.progress_bar)
        
        # Details text
        details_label = QLabel("📋 Progress Log:")
        details_label.setStyleSheet("color: #00d2ff; font-weight: bold; font-size: 11pt;")
        layout.addWidget(details_label)
        
        self.details_text = QTextEdit()
        self.details_text.setReadOnly(True)
        layout.addWidget(self.details_text)
        
        # Stats frame
        stats_frame = QFrame()
        stats_layout = QVBoxLayout()
        
        self.stats_label = QLabel("📊 Statistics: Starting...")
        self.stats_label.setStyleSheet("color: #bbdefb; font-size: 11pt;")
        stats_layout.addWidget(self.stats_label)
        
        stats_frame.setLayout(stats_layout)
        layout.addWidget(stats_frame)
        
        # Cancel button
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        
        self.cancel_btn = QPushButton("⏸️  Cancel")
        self.cancel_btn.clicked.connect(self.reject)
        button_layout.addWidget(self.cancel_btn)
        
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
        
        # Start animation
        self._start_title_animation()
    
    def _start_title_animation(self):
        """Animate title to show activity"""
        self.animation_timer = QTimer()
        self.animation_state = 0
        
        def animate():
            dots = "." * (self.animation_state % 4)
            self.title_label.setText(f"🧠 Intelligent Agent Working{dots}")
            self.animation_state += 1
        
        self.animation_timer.timeout.connect(animate)
        self.animation_timer.start(500)  # Update every 500ms
    
    def set_total_steps(self, total: int):
        """Set total number of steps"""
        self.total_steps = total
        self.progress_bar.setMaximum(total * 10)  # 10 units per step
    
    def update_step(self, step_name: str, details: str = ""):
        """Update current step"""
        self.current_step += 1
        
        # Update labels
        self.step_label.setText(f"Step {self.current_step}/{self.total_steps}: {step_name}")
        
        # Update progress
        progress = int((self.current_step / self.total_steps) * 100)
        self.progress_bar.setValue(progress)
        
        # Add to details
        timestamp = QTimer()
        self.details_text.append(f"✅ {step_name}")
        if details:
            self.details_text.append(f"   {details}")
        self.details_text.append("")
        
        # Scroll to bottom
        self.details_text.verticalScrollBar().setValue(
            self.details_text.verticalScrollBar().maximum()
        )
        
        # Process events to update UI
        from PyQt6.QtWidgets import QApplication
        QApplication.processEvents()
    
    def update_stats(self, stats: dict):
        """Update statistics"""
        stats_text = "📊 Statistics: "
        stats_parts = []
        
        if 'sources' in stats:
            stats_parts.append(f"Sources: {stats['sources']}")
        if 'images' in stats:
            stats_parts.append(f"Images: {stats['images']}")
        if 'audio' in stats:
            stats_parts.append(f"Audio: {stats['audio']}")
        if 'pages_scraped' in stats:
            stats_parts.append(f"Pages: {stats['pages_scraped']}")
        
        stats_text += " | ".join(stats_parts)
        self.stats_label.setText(stats_text)
        
        from PyQt6.QtWidgets import QApplication
        QApplication.processEvents()
    
    def set_complete(self):
        """Mark as complete"""
        if hasattr(self, 'animation_timer'):
            self.animation_timer.stop()
        
        self.title_label.setText("✅ Research Complete!")
        self.title_label.setStyleSheet("color: #4caf50;")
        self.step_label.setText("All steps completed successfully")
        self.step_label.setStyleSheet("color: #81c784;")
        self.progress_bar.setValue(100)
        self.progress_bar.setFormat("100% Complete ✅")
        
        self.cancel_btn.setText("✅ Close")
        self.cancel_btn.setStyleSheet("""
            QPushButton {
                background-color: #2e7d32;
            }
            QPushButton:hover {
                background-color: #43a047;
            }
        """)
        self.cancel_btn.clicked.disconnect()
        self.cancel_btn.clicked.connect(self.accept)
        
        # Add completion message
        self.details_text.append("\n" + "="*50)
        self.details_text.append("🎉 RESEARCH COMPLETED SUCCESSFULLY!")
        self.details_text.append("="*50)
        
        # Scroll to bottom
        self.details_text.verticalScrollBar().setValue(
            self.details_text.verticalScrollBar().maximum()
        )
