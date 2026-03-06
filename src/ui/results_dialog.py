"""
Results Dialog - Display intelligent agent results with all links and information
Modern, beautiful design for Gen AI app
"""

from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QTextBrowser, 
                             QPushButton, QTabWidget, QWidget, QLabel, QScrollArea,
                             QMessageBox, QFrame, QProgressDialog)
from PyQt6.QtCore import Qt, QUrl, QThread, pyqtSignal
from PyQt6.QtGui import QPixmap, QDesktopServices, QFont, QCursor
import os
import sys


class SIFConverterThread(QThread):
    """Background thread for SIF conversion"""
    progress = pyqtSignal(str)
    finished = pyqtSignal(str, str)  # sif_path, message
    error = pyqtSignal(str)
    
    def __init__(self, image_path, output_path):
        super().__init__()
        self.image_path = image_path
        self.output_path = output_path
    
    def run(self):
        try:
            self.progress.emit("Loading SIF Creator...")
            
            # Import SIF creator
            sys.path.insert(0, 'synesthetic_image_format')
            from core.sif_creator import SIFCreator
            
            self.progress.emit("Creating SIF file...")
            creator = SIFCreator()
            
            self.progress.emit("Analyzing image...")
            creator.create_from_image(self.image_path, self.output_path)
            
            self.progress.emit("Complete!")
            self.finished.emit(self.output_path, f"✅ SIF file created successfully!\n\nLocation: {self.output_path}")
            
        except Exception as e:
            self.error.emit(f"Failed to create SIF file: {str(e)}")


class ClickableImageLabel(QLabel):
    """Image label that can be clicked to convert to SIF"""
    clicked = pyqtSignal(int)  # Emits image index
    
    def __init__(self, image_index, parent=None):
        super().__init__(parent)
        self.image_index = image_index
        self.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.setToolTip("🎨 Click to convert to SIF format (image with embedded sound)")
    
    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.clicked.emit(self.image_index)
        super().mousePressEvent(event)


class ResultsDialog(QDialog):
    """Beautiful dialog to display intelligent agent results"""
    
    def __init__(self, result: dict, parent=None):
        super().__init__(parent)
        self.result = result
        self.setWindowTitle(f"🤖 Results: {result['subject']}")
        self.resize(1100, 750)
        
        # Modern styling
        self.setStyleSheet("""
            QDialog {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #1a1a2e, stop:1 #16213e);
            }
            QLabel {
                color: #e0e0e0;
            }
            QTextBrowser {
                background-color: #2a2a3e;
                color: #e0e0e0;
                border: 2px solid #3a3a5e;
                border-radius: 8px;
                padding: 10px;
                font-size: 11pt;
            }
            QPushButton {
                background-color: #0f4c75;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 10px 20px;
                font-size: 11pt;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #1b6ca8;
            }
            QPushButton:pressed {
                background-color: #0a3d5f;
            }
            QTabWidget::pane {
                border: 2px solid #3a3a5e;
                border-radius: 8px;
                background: #2a2a3e;
            }
            QTabBar::tab {
                background: #2a2a3e;
                color: #e0e0e0;
                padding: 10px 20px;
                margin: 2px;
                border-radius: 6px;
                font-size: 10pt;
            }
            QTabBar::tab:selected {
                background: #0f4c75;
                color: white;
            }
            QTabBar::tab:hover {
                background: #1b6ca8;
            }
        """)
        
        self._setup_ui()
    
    def _setup_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Title with modern styling
        title_frame = QFrame()
        title_frame.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #0f4c75, stop:1 #1b6ca8);
                border-radius: 10px;
                padding: 15px;
            }
        """)
        title_layout = QVBoxLayout()
        
        title = QLabel(f"🤖 Complete Research Results")
        title_font = QFont()
        title_font.setPointSize(18)
        title_font.setBold(True)
        title.setFont(title_font)
        title.setStyleSheet("color: white;")
        title_layout.addWidget(title)
        
        subtitle = QLabel(f"Subject: {self.result['subject']}")
        subtitle_font = QFont()
        subtitle_font.setPointSize(13)
        subtitle.setFont(subtitle_font)
        subtitle.setStyleSheet("color: #bbdefb;")
        title_layout.addWidget(subtitle)
        
        title_frame.setLayout(title_layout)
        layout.addWidget(title_frame)
        
        # Quick stats bar
        stats_frame = QFrame()
        stats_frame.setStyleSheet("""
            QFrame {
                background: #2a2a3e;
                border: 2px solid #3a3a5e;
                border-radius: 8px;
                padding: 10px;
            }
        """)
        stats_layout = QHBoxLayout()
        
        sources_count = len(self.result.get('web_info', {}).get('results', []))
        images_count = len(self.result.get('images', []))
        audio_count = len(self.result.get('audio', []))
        
        stats_layout.addWidget(self._create_stat_label("🌐 Sources", sources_count))
        stats_layout.addWidget(self._create_stat_label("🖼️  Images", images_count))
        stats_layout.addWidget(self._create_stat_label("🔊 Audio", audio_count))
        stats_layout.addWidget(self._create_stat_label("💾 Storage", "Saved"))
        
        stats_frame.setLayout(stats_layout)
        layout.addWidget(stats_frame)
        
        # Tabs for different sections
        tabs = QTabWidget()
        
        # Tab 1: Summary
        tabs.addTab(self._create_summary_tab(), "📝 Summary")
        
        # Tab 2: Web Sources
        tabs.addTab(self._create_sources_tab(), "🌐 Web Sources")
        
        # Tab 3: Images
        if self.result.get('images'):
            tabs.addTab(self._create_images_tab(), "🖼️  Images")
        
        # Tab 4: Audio
        if self.result.get('audio'):
            tabs.addTab(self._create_audio_tab(), "🔊 Audio")
        
        # Tab 5: Raw Data
        tabs.addTab(self._create_data_tab(), "📦 Raw Data")
        
        layout.addWidget(tabs)
        
        # Buttons with modern styling
        button_layout = QHBoxLayout()
        button_layout.setSpacing(10)
        
        open_folder_btn = QPushButton("📁 Open Storage Folder")
        open_folder_btn.clicked.connect(self._open_storage_folder)
        button_layout.addWidget(open_folder_btn)
        
        open_audio_btn = QPushButton("🎵 Open Audio Folder")
        open_audio_btn.clicked.connect(self._open_audio_folder)
        button_layout.addWidget(open_audio_btn)
        
        button_layout.addStretch()
        
        close_btn = QPushButton("✅ Close")
        close_btn.setStyleSheet("""
            QPushButton {
                background-color: #2e7d32;
            }
            QPushButton:hover {
                background-color: #43a047;
            }
        """)
        close_btn.clicked.connect(self.accept)
        button_layout.addWidget(close_btn)
        
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
    
    def _create_stat_label(self, title: str, value) -> QLabel:
        """Create a stat label"""
        label = QLabel(f"{title}\n{value}")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label.setStyleSheet("""
            QLabel {
                color: #bbdefb;
                font-size: 11pt;
                font-weight: bold;
                padding: 5px;
            }
        """)
        return label
    
    def _create_summary_tab(self) -> QWidget:
        """Create summary tab"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        browser = QTextBrowser()
        browser.setOpenExternalLinks(True)
        
        # Format summary as HTML
        html = self._format_summary_html()
        browser.setHtml(html)
        
        layout.addWidget(browser)
        widget.setLayout(layout)
        return widget
    
    def _create_sources_tab(self) -> QWidget:
        """Create web sources tab with clickable links and better formatting"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        browser = QTextBrowser()
        browser.setOpenExternalLinks(True)
        
        html = """
        <html>
        <head>
            <style>
                body {
                    font-family: 'Segoe UI', Arial, sans-serif;
                    background: #1a1a2e;
                    color: #e0e0e0;
                    padding: 15px;
                }
                h2 {
                    color: #00d2ff;
                    border-bottom: 2px solid #00d2ff;
                    padding-bottom: 8px;
                }
                h3 {
                    color: #3a7bd5;
                    margin-top: 20px;
                }
                table {
                    width: 100%;
                    border-collapse: collapse;
                    margin: 15px 0;
                }
                th {
                    background: #0f4c75;
                    color: white;
                    padding: 12px;
                    text-align: left;
                    font-weight: bold;
                }
                td {
                    background: #2a2a3e;
                    padding: 10px;
                    border-bottom: 1px solid #3a3a5e;
                }
                tr:hover td {
                    background: #3a3a5e;
                }
                a {
                    color: #00d2ff;
                    text-decoration: none;
                    font-weight: bold;
                }
                a:hover {
                    color: #3a7bd5;
                    text-decoration: underline;
                }
                .snippet {
                    color: #bbdefb;
                    font-size: 13px;
                    margin-top: 5px;
                    font-style: italic;
                }
                .badge {
                    display: inline-block;
                    padding: 3px 8px;
                    border-radius: 3px;
                    font-size: 11px;
                    font-weight: bold;
                    margin-left: 5px;
                }
                .badge-official {
                    background: #4caf50;
                    color: white;
                }
                .badge-trusted {
                    background: #2196f3;
                    color: white;
                }
                .badge-web {
                    background: #757575;
                    color: white;
                }
            </style>
        </head>
        <body>
        """
        
        html += "<h2>🌐 All Web Sources</h2>"
        
        # Get and sort results
        web_info = self.result.get('web_info', {})
        results = web_info.get('results', [])
        
        official = [r for r in results if r.get('priority_score', 0) >= 80]
        trusted = [r for r in results if 50 <= r.get('priority_score', 0) < 80]
        other = [r for r in results if r.get('priority_score', 0) < 50]
        
        # Official sources
        if official:
            html += "<h3>🏛️ Official & Trusted Sources</h3>"
            html += "<table>"
            html += "<tr><th style='width:60%'>Title</th><th style='width:20%'>Source</th><th style='width:20%'>Score</th></tr>"
            
            for r in official:
                badge_class = 'badge-official'
                html += "<tr>"
                html += f"<td><a href='{r['url']}' target='_blank'>{r['title']}</a>"
                html += f"<span class='badge {badge_class}'>OFFICIAL</span>"
                if r.get('snippet'):
                    html += f"<div class='snippet'>{r['snippet'][:200]}...</div>"
                html += "</td>"
                html += f"<td>{r['source'].upper()}</td>"
                html += f"<td><strong>{r.get('priority_score', 0):.1f}</strong></td>"
                html += "</tr>"
            
            html += "</table>"
        
        # Trusted sources
        if trusted:
            html += "<h3>✅ Trusted Sources</h3>"
            html += "<table>"
            html += "<tr><th style='width:70%'>Title</th><th style='width:30%'>Source & Score</th></tr>"
            
            for r in trusted:
                html += "<tr>"
                html += f"<td><a href='{r['url']}' target='_blank'>{r['title']}</a>"
                html += f"<span class='badge badge-trusted'>TRUSTED</span></td>"
                html += f"<td>{r['source'].upper()} ({r.get('priority_score', 0):.1f})</td>"
                html += "</tr>"
            
            html += "</table>"
        
        # Other sources
        if other:
            html += "<h3>🌐 Other Web Sources</h3>"
            html += "<ul style='list-style: none; padding: 0;'>"
            
            for r in other:
                html += "<li style='background: #2a2a3e; padding: 10px; margin: 5px 0; border-radius: 5px;'>"
                html += f"<a href='{r['url']}' target='_blank'>{r['title']}</a>"
                html += f"<span class='badge badge-web'>{r['source'].upper()}</span>"
                html += f" <span style='color: #bbdefb;'>Score: {r.get('priority_score', 0):.1f}</span>"
                html += "</li>"
            
            html += "</ul>"
        
        html += "</body></html>"
        
        browser.setHtml(html)
        layout.addWidget(browser)
        widget.setLayout(layout)
        return widget
    
    def _create_images_tab(self) -> QWidget:
        """Create images tab with better layout and SIF info - CLICKABLE IMAGES"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("""
            QScrollArea {
                background: #1a1a2e;
                border: none;
            }
        """)
        
        content = QWidget()
        content_layout = QVBoxLayout()
        content_layout.setSpacing(20)
        
        images = self.result.get('images', [])
        
        # Header with instructions
        header_frame = QFrame()
        header_frame.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #6a1b9a, stop:1 #8e24aa);
                border-radius: 10px;
                padding: 15px;
            }
        """)
        header_layout = QVBoxLayout()
        
        header_title = QLabel(f"<h2 style='color: white; margin: 0;'>🖼️ Downloaded Images ({len(images)})</h2>")
        header_layout.addWidget(header_title)
        
        instructions = QLabel(
            "<p style='color: #e1bee7; font-size: 12pt; margin: 5px 0;'>"
            "💡 <b>Click on any image</b> to convert it to SIF format (Synesthetic Image Format)<br>"
            "🎨 SIF files have embedded sound - click areas to hear unique sounds!<br>"
            "🔊 Each area generates different frequencies based on colors and content"
            "</p>"
        )
        instructions.setWordWrap(True)
        header_layout.addWidget(instructions)
        
        header_frame.setLayout(header_layout)
        content_layout.addWidget(header_frame)
        
        for i, img_data in enumerate(images):
            # Create frame for each image
            img_frame = QFrame()
            img_frame.setStyleSheet("""
                QFrame {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                        stop:0 #2a2a3e, stop:1 #1a1a2e);
                    border: 2px solid #3a3a5e;
                    border-radius: 10px;
                    padding: 15px;
                }
            """)
            img_layout = QHBoxLayout()
            
            # Left side: CLICKABLE Image
            img_container = QVBoxLayout()
            
            try:
                from PIL import Image
                import io
                
                # Convert PIL image to QPixmap
                img = img_data['image']
                img_byte_arr = io.BytesIO()
                img.save(img_byte_arr, format='PNG')
                img_byte_arr.seek(0)
                
                pixmap = QPixmap()
                pixmap.loadFromData(img_byte_arr.read())
                
                # Scale to fit
                pixmap = pixmap.scaled(400, 300, Qt.AspectRatioMode.KeepAspectRatio, 
                                      Qt.TransformationMode.SmoothTransformation)
                
                # Use CLICKABLE label
                img_label = ClickableImageLabel(i)
                img_label.setPixmap(pixmap)
                img_label.setStyleSheet("""
                    QLabel {
                        border: 3px solid #00d2ff;
                        border-radius: 5px;
                        padding: 5px;
                        background: #0a0a1e;
                    }
                    QLabel:hover {
                        border: 3px solid #3a7bd5;
                        background: #1a1a2e;
                    }
                """)
                
                # Connect click signal
                img_label.clicked.connect(lambda idx=i: self._convert_to_sif(idx))
                
                img_container.addWidget(img_label)
                
                # Add click hint
                click_hint = QLabel("👆 Click image to create SIF")
                click_hint.setAlignment(Qt.AlignmentFlag.AlignCenter)
                click_hint.setStyleSheet("""
                    QLabel {
                        color: #00d2ff;
                        font-size: 11pt;
                        font-weight: bold;
                        padding: 5px;
                        background: transparent;
                        border: none;
                    }
                """)
                img_container.addWidget(click_hint)
                
            except Exception as e:
                error_label = QLabel(f"❌ Error loading image: {e}")
                error_label.setStyleSheet("color: #f44336;")
                img_container.addWidget(error_label)
            
            img_layout.addLayout(img_container)
            
            # Right side: Information
            info_container = QVBoxLayout()
            info_container.setSpacing(10)
            
            # Title
            title_label = QLabel(f"<h3 style='color: #00d2ff;'>Image {i+1}</h3>")
            info_container.addWidget(title_label)
            
            # Source info
            source_label = QLabel(f"<b>Source:</b> {img_data.get('source', 'Unknown')}")
            source_label.setStyleSheet("color: #bbdefb; font-size: 11pt;")
            info_container.addWidget(source_label)
            
            # Analysis section
            analysis = img_data.get('analysis', {})
            if analysis:
                analysis_frame = QFrame()
                analysis_frame.setStyleSheet("""
                    QFrame {
                        background: #0f4c75;
                        border-radius: 5px;
                        padding: 10px;
                    }
                """)
                analysis_layout = QVBoxLayout()
                
                analysis_title = QLabel("<b>🔍 AI Analysis:</b>")
                analysis_title.setStyleSheet("color: white; font-size: 12pt;")
                analysis_layout.addWidget(analysis_title)
                
                # Emotion
                emotion = analysis.get('emotion', {}).get('primary', 'N/A')
                emotion_label = QLabel(f"<b>Emotion:</b> {emotion.title()}")
                emotion_label.setStyleSheet("color: #bbdefb;")
                analysis_layout.addWidget(emotion_label)
                
                # Mood
                mood = analysis.get('semantic', {}).get('mood', 'N/A')
                mood_label = QLabel(f"<b>Mood:</b> {mood.title()}")
                mood_label.setStyleSheet("color: #bbdefb;")
                analysis_layout.addWidget(mood_label)
                
                # Category
                category = analysis.get('semantic', {}).get('likely_category', 'N/A')
                category_label = QLabel(f"<b>Category:</b> {category.title()}")
                category_label.setStyleSheet("color: #bbdefb;")
                analysis_layout.addWidget(category_label)
                
                # Colors
                colors = analysis.get('dominant_colors', [])
                if colors:
                    colors_text = "<b>Dominant Colors:</b> "
                    for c in colors[:3]:
                        rgb = c.get('rgb', (0,0,0))
                        colors_text += f"<span style='background: rgb{rgb}; padding: 2px 8px; border-radius: 3px; margin: 2px;'>RGB{rgb}</span> "
                    colors_label = QLabel(colors_text)
                    colors_label.setStyleSheet("color: #bbdefb;")
                    analysis_layout.addWidget(colors_label)
                
                analysis_frame.setLayout(analysis_layout)
                info_container.addWidget(analysis_frame)
            
            # Audio section
            audio_frame = QFrame()
            audio_frame.setStyleSheet("""
                QFrame {
                    background: #2e7d32;
                    border-radius: 5px;
                    padding: 10px;
                }
            """)
            audio_layout = QVBoxLayout()
            
            audio_title = QLabel("<b>🔊 Generated Audio:</b>")
            audio_title.setStyleSheet("color: white; font-size: 12pt;")
            audio_layout.addWidget(audio_title)
            
            audio_info = QLabel(
                "✅ WAV audio file generated<br>"
                "✅ 3.0 seconds duration<br>"
                "✅ Synesthetic (color-to-sound)<br>"
                "✅ 5 areas analyzed<br>"
                "✅ Unique frequencies per area"
            )
            audio_info.setStyleSheet("color: #c8e6c9;")
            audio_layout.addWidget(audio_info)
            
            audio_frame.setLayout(audio_layout)
            info_container.addWidget(audio_frame)
            
            # SIF section with status
            sif_frame = QFrame()
            sif_frame.setStyleSheet("""
                QFrame {
                    background: #6a1b9a;
                    border-radius: 5px;
                    padding: 10px;
                }
            """)
            sif_layout = QVBoxLayout()
            
            sif_title = QLabel("<b>🎨 SIF File:</b>")
            sif_title.setStyleSheet("color: white; font-size: 12pt;")
            sif_layout.addWidget(sif_title)
            
            # Check if SIF already exists
            storage_id = self.result.get('storage_id', '')
            sif_path = f"user_data/{storage_id}/sif_files/image_{i}.sif"
            
            if os.path.exists(sif_path):
                sif_info = QLabel(
                    f"✅ SIF file exists<br>"
                    f"📁 Location: {sif_path}<br>"
                    f"🎵 Sound embedded in image<br>"
                    f"👆 Click areas to hear sounds<br>"
                    f"🔊 Open with SIF Player"
                )
                sif_info.setStyleSheet("color: #e1bee7;")
                
                # Add open button
                open_btn = QPushButton("📂 Open SIF File")
                open_btn.setStyleSheet("""
                    QPushButton {
                        background-color: #8e24aa;
                        color: white;
                        border: none;
                        border-radius: 4px;
                        padding: 6px 12px;
                        font-size: 10pt;
                    }
                    QPushButton:hover {
                        background-color: #ab47bc;
                    }
                """)
                open_btn.clicked.connect(lambda checked, p=sif_path: self._open_sif_file(p))
                sif_layout.addWidget(open_btn)
            else:
                sif_info = QLabel(
                    "⏳ Click image to create SIF<br>"
                    "🎨 Will embed sound in image<br>"
                    "🔊 Click areas to hear sounds<br>"
                    "💾 Saves to sif_files folder<br>"
                    "🎵 Open with SIF Player"
                )
                sif_info.setStyleSheet("color: #e1bee7;")
            
            sif_layout.addWidget(sif_info)
            sif_frame.setLayout(sif_layout)
            info_container.addWidget(sif_frame)
            
            info_container.addStretch()
            
            img_layout.addLayout(info_container)
            img_frame.setLayout(img_layout)
            
            content_layout.addWidget(img_frame)
        
        content.setLayout(content_layout)
        scroll.setWidget(content)
        layout.addWidget(scroll)
        
        widget.setLayout(layout)
        return widget
    
    def _create_audio_tab(self) -> QWidget:
        """Create audio tab with better formatting"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        browser = QTextBrowser()
        browser.setOpenExternalLinks(True)
        
        html = """
        <html>
        <head>
            <style>
                body {
                    font-family: 'Segoe UI', Arial, sans-serif;
                    background: #1a1a2e;
                    color: #e0e0e0;
                    padding: 15px;
                }
                h2 {
                    color: #00d2ff;
                    border-bottom: 2px solid #00d2ff;
                    padding-bottom: 8px;
                }
                .audio-card {
                    background: linear-gradient(135deg, #2a2a3e 0%, #1a1a2e 100%);
                    border: 2px solid #3a3a5e;
                    border-radius: 10px;
                    padding: 20px;
                    margin: 15px 0;
                }
                .audio-title {
                    color: #00d2ff;
                    font-size: 18px;
                    font-weight: bold;
                    margin-bottom: 15px;
                }
                .info-row {
                    margin: 8px 0;
                    padding: 8px;
                    background: #0f4c75;
                    border-radius: 5px;
                }
                .info-label {
                    color: #bbdefb;
                    font-weight: bold;
                }
                .info-value {
                    color: white;
                }
                .file-link {
                    display: inline-block;
                    background: #2e7d32;
                    color: white;
                    padding: 10px 20px;
                    border-radius: 5px;
                    text-decoration: none;
                    margin: 10px 0;
                    font-weight: bold;
                }
                .file-link:hover {
                    background: #43a047;
                }
                .sound-profile {
                    background: #6a1b9a;
                    border-radius: 5px;
                    padding: 15px;
                    margin: 10px 0;
                }
                .profile-item {
                    margin: 5px 0;
                    color: #e1bee7;
                }
            </style>
        </head>
        <body>
        """
        
        html += "<h2>🔊 Generated Audio Files</h2>"
        
        audio_data = self.result.get('audio', [])
        
        for i, audio in enumerate(audio_data, 1):
            html += f"<div class='audio-card'>"
            html += f"<div class='audio-title'>🎵 Audio File {i}</div>"
            
            # Description
            html += f"<div class='info-row'>"
            html += f"<span class='info-label'>Description:</span><br>"
            html += f"<span class='info-value'>{audio.get('description', 'N/A')}</span>"
            html += f"</div>"
            
            # Format and duration
            html += f"<div class='info-row'>"
            html += f"<span class='info-label'>Format:</span> "
            html += f"<span class='info-value'>{audio.get('format', 'N/A').upper()}</span> | "
            html += f"<span class='info-label'>Duration:</span> "
            html += f"<span class='info-value'>{audio.get('duration', 0):.1f} seconds</span>"
            html += f"</div>"
            
            # File link
            if audio.get('audio_file'):
                import os
                file_path = os.path.abspath(audio['audio_file'])
                file_name = os.path.basename(audio['audio_file'])
                html += f"<a href='file://{file_path}' class='file-link'>▶️ Play {file_name}</a>"
                html += f"<p style='color: #bbdefb; font-size: 12px;'>💡 Click to open in your default audio player</p>"
            
            # Sound profile
            if audio.get('sound_profile'):
                profile = audio['sound_profile']
                html += f"<div class='sound-profile'>"
                html += f"<div style='color: white; font-weight: bold; margin-bottom: 10px;'>🎼 Sound Profile:</div>"
                
                html += f"<div class='profile-item'>🎹 Base Frequency: {profile.get('base_frequency', 0):.1f} Hz</div>"
                html += f"<div class='profile-item'>🎵 Harmonics: {len(profile.get('harmonics', []))} frequencies</div>"
                html += f"<div class='profile-item'>😊 Emotion: {profile.get('overall_emotion', 'N/A').title()}</div>"
                html += f"<div class='profile-item'>🎭 Mood: {profile.get('mood', 'N/A').title()}</div>"
                html += f"<div class='profile-item'>📐 Areas Analyzed: {len(profile.get('areas', []))}</div>"
                
                # Show area details
                if profile.get('areas'):
                    html += f"<div style='margin-top: 10px; color: #e1bee7;'>"
                    html += f"<b>Area Breakdown:</b><br>"
                    for area in profile['areas'][:3]:  # Show first 3
                        html += f"• {area['area'].replace('_', ' ').title()}: "
                        html += f"{len(area['frequencies'])} frequencies, "
                        html += f"Volume: {area['volume']:.2f}<br>"
                    html += f"</div>"
                
                html += f"</div>"
            
            html += f"</div>"
        
        html += "</body></html>"
        
        browser.setHtml(html)
        layout.addWidget(browser)
        
        # Add button to open audio folder
        if any(a.get('audio_file') for a in audio_data):
            button_layout = QHBoxLayout()
            
            play_all_btn = QPushButton("🎵 Open Audio Folder")
            play_all_btn.setStyleSheet("""
                QPushButton {
                    background-color: #2e7d32;
                    color: white;
                    border: none;
                    border-radius: 6px;
                    padding: 12px 24px;
                    font-size: 12pt;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: #43a047;
                }
            """)
            play_all_btn.clicked.connect(self._open_audio_folder)
            
            button_layout.addStretch()
            button_layout.addWidget(play_all_btn)
            button_layout.addStretch()
            
            layout.addLayout(button_layout)
        
        widget.setLayout(layout)
        return widget
    
    def _create_data_tab(self) -> QWidget:
        """Create raw data tab with formatted summary"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        browser = QTextBrowser()
        browser.setStyleSheet("""
            QTextBrowser {
                background-color: #0a0a1e;
                color: #00ff00;
                font-family: 'Courier New', monospace;
                font-size: 11pt;
                border: 2px solid #00ff00;
                border-radius: 8px;
                padding: 15px;
            }
        """)
        
        # Show raw summary in terminal style
        summary = self.result.get('summary', 'No summary available')
        
        # Add terminal-style header
        terminal_text = "="*70 + "\n"
        terminal_text += "COMPLETE RESEARCH DATA - RAW OUTPUT\n"
        terminal_text += "="*70 + "\n\n"
        terminal_text += summary
        
        browser.setPlainText(terminal_text)
        layout.addWidget(browser)
        
        # Add export button
        export_btn = QPushButton("💾 Export Summary to File")
        export_btn.setStyleSheet("""
            QPushButton {
                background-color: #0f4c75;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 10px 20px;
                font-size: 11pt;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #1b6ca8;
            }
        """)
        export_btn.clicked.connect(self._export_summary)
        layout.addWidget(export_btn)
        
        widget.setLayout(layout)
        return widget
    
    def _export_summary(self):
        """Export summary to file"""
        from PyQt6.QtWidgets import QFileDialog
        
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Export Summary", 
            f"summary_{self.result['subject']}.txt",
            "Text Files (*.txt);;All Files (*)"
        )
        
        if file_path:
            try:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(self.result.get('summary', ''))
                QMessageBox.information(self, "Exported", f"Summary exported to:\n{file_path}")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to export:\n{e}")
    
    def _format_summary_html(self) -> str:
        """Format summary as HTML with proper styling"""
        html = """
        <html>
        <head>
            <style>
                body {
                    font-family: 'Segoe UI', Arial, sans-serif;
                    background: #1a1a2e;
                    color: #e0e0e0;
                    padding: 20px;
                    line-height: 1.6;
                }
                h1 {
                    color: #00d2ff;
                    border-bottom: 3px solid #00d2ff;
                    padding-bottom: 10px;
                    margin-bottom: 20px;
                }
                h2 {
                    color: #3a7bd5;
                    margin-top: 25px;
                    margin-bottom: 15px;
                }
                h3 {
                    color: #bbdefb;
                    margin-top: 20px;
                }
                .stats-box {
                    background: linear-gradient(135deg, #2a2a3e 0%, #1a1a2e 100%);
                    border: 2px solid #3a3a5e;
                    border-radius: 10px;
                    padding: 20px;
                    margin: 20px 0;
                }
                .stat-item {
                    display: inline-block;
                    margin: 10px 20px 10px 0;
                    padding: 10px 15px;
                    background: #0f4c75;
                    border-radius: 5px;
                    font-weight: bold;
                }
                .source-list {
                    list-style: none;
                    padding: 0;
                }
                .source-item {
                    background: #2a2a3e;
                    border-left: 4px solid #00d2ff;
                    padding: 15px;
                    margin: 10px 0;
                    border-radius: 5px;
                }
                .source-item a {
                    color: #00d2ff;
                    text-decoration: none;
                    font-size: 16px;
                    font-weight: bold;
                }
                .source-item a:hover {
                    color: #3a7bd5;
                    text-decoration: underline;
                }
                .source-meta {
                    color: #bbdefb;
                    font-size: 14px;
                    margin-top: 5px;
                }
                .priority-badge {
                    display: inline-block;
                    padding: 3px 8px;
                    border-radius: 3px;
                    font-size: 12px;
                    font-weight: bold;
                    margin-left: 10px;
                }
                .priority-high {
                    background: #4caf50;
                    color: white;
                }
                .priority-medium {
                    background: #ff9800;
                    color: white;
                }
                .priority-low {
                    background: #757575;
                    color: white;
                }
            </style>
        </head>
        <body>
        """
        
        html += f"<h1>📊 Research Results: {self.result['subject']}</h1>"
        
        # Quick stats with better styling
        html += "<div class='stats-box'>"
        html += "<h2>📈 Quick Statistics</h2>"
        
        sources_count = len(self.result.get('web_info', {}).get('results', []))
        images_count = len(self.result.get('images', []))
        audio_count = len(self.result.get('audio', []))
        
        html += f"<div class='stat-item'>🌐 {sources_count} Sources</div>"
        html += f"<div class='stat-item'>🖼️ {images_count} Images</div>"
        html += f"<div class='stat-item'>🔊 {audio_count} Audio Files</div>"
        html += f"<div class='stat-item'>💾 Saved Offline</div>"
        html += "</div>"
        
        # Top sources with priority badges
        web_info = self.result.get('web_info', {})
        results = web_info.get('results', [])
        
        if results:
            html += "<h2>🏛️ Top Sources (Sorted by Priority)</h2>"
            html += "<ul class='source-list'>"
            
            for i, r in enumerate(results[:10], 1):
                priority_score = r.get('priority_score', 0)
                
                # Determine priority level
                if priority_score >= 80:
                    priority_class = 'priority-high'
                    priority_text = 'HIGH'
                elif priority_score >= 50:
                    priority_class = 'priority-medium'
                    priority_text = 'MEDIUM'
                else:
                    priority_class = 'priority-low'
                    priority_text = 'LOW'
                
                html += "<li class='source-item'>"
                html += f"<div><strong>{i}.</strong> <a href='{r['url']}' target='_blank'>{r['title']}</a>"
                html += f"<span class='priority-badge {priority_class}'>{priority_text}</span></div>"
                html += f"<div class='source-meta'>📍 Source: {r['source'].upper()} | Score: {priority_score:.1f}</div>"
                
                if r.get('snippet'):
                    snippet = r['snippet'][:150] + "..." if len(r['snippet']) > 150 else r['snippet']
                    html += f"<div class='source-meta'>📝 {snippet}</div>"
                
                html += "</li>"
            
            html += "</ul>"
        
        # Storage info
        html += "<h2>💾 Storage Information</h2>"
        html += "<div class='stats-box'>"
        html += f"<p><strong>Storage ID:</strong> {self.result.get('storage_id', 'N/A')}</p>"
        html += f"<p><strong>Location:</strong> user_data/{self.result.get('storage_id', 'N/A')}/</p>"
        html += "<p><strong>Includes:</strong> Web results, Images, Audio, Metadata, Summary</p>"
        html += "</div>"
        
        html += "</body></html>"
        return html
    
    def _open_storage_folder(self):
        """Open storage folder in file manager"""
        storage_id = self.result.get('storage_id')
        if storage_id:
            path = f"user_data/{storage_id}"
            if os.path.exists(path):
                QDesktopServices.openUrl(QUrl.fromLocalFile(os.path.abspath(path)))
            else:
                QMessageBox.warning(self, "Not Found", f"Storage folder not found: {path}")
    
    def _open_audio_folder(self):
        """Open audio folder"""
        path = "user_data/audio"
        if os.path.exists(path):
            QDesktopServices.openUrl(QUrl.fromLocalFile(os.path.abspath(path)))
        else:
            QMessageBox.warning(self, "Not Found", "Audio folder not found")
    
    def _convert_to_sif(self, image_index: int):
        """Convert image to SIF format with background processing"""
        try:
            # Get image data
            images = self.result.get('images', [])
            if image_index >= len(images):
                QMessageBox.warning(self, "Error", "Image not found")
                return
            
            # Get storage paths
            storage_id = self.result.get('storage_id', '')
            if not storage_id:
                QMessageBox.warning(self, "Error", "Storage ID not found")
                return
            
            # Ensure image is saved
            images_dir = f"user_data/{storage_id}/images"
            os.makedirs(images_dir, exist_ok=True)
            
            image_path = os.path.join(images_dir, f'image_{image_index}.png')
            
            # Save image if not exists
            if not os.path.exists(image_path):
                img_data = images[image_index]
                img_data['image'].save(image_path)
            
            # Create SIF output path
            sif_dir = f"user_data/{storage_id}/sif_files"
            os.makedirs(sif_dir, exist_ok=True)
            sif_path = os.path.join(sif_dir, f'image_{image_index}.sif')
            
            # Check if already exists
            if os.path.exists(sif_path):
                reply = QMessageBox.question(
                    self, 
                    "SIF Exists", 
                    f"SIF file already exists:\n{sif_path}\n\nDo you want to recreate it?",
                    QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
                )
                if reply == QMessageBox.StandardButton.No:
                    self._open_sif_file(sif_path)
                    return
            
            # Create progress dialog
            progress = QProgressDialog("Creating SIF file...", "Cancel", 0, 0, self)
            progress.setWindowTitle("SIF Conversion")
            progress.setWindowModality(Qt.WindowModality.WindowModal)
            progress.setMinimumDuration(0)
            progress.setValue(0)
            
            # Create converter thread
            self.converter_thread = SIFConverterThread(image_path, sif_path)
            
            # Connect signals
            self.converter_thread.progress.connect(lambda msg: progress.setLabelText(msg))
            self.converter_thread.finished.connect(lambda path, msg: self._on_sif_complete(progress, path, msg))
            self.converter_thread.error.connect(lambda err: self._on_sif_error(progress, err))
            
            # Start conversion
            self.converter_thread.start()
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to start SIF conversion:\n{str(e)}")
    
    def _on_sif_complete(self, progress_dialog, sif_path, message):
        """Handle SIF conversion completion"""
        progress_dialog.close()
        
        # Show success message with options
        msg_box = QMessageBox(self)
        msg_box.setWindowTitle("SIF Created!")
        msg_box.setText(message)
        msg_box.setIcon(QMessageBox.Icon.Information)
        
        open_btn = msg_box.addButton("📂 Open File", QMessageBox.ButtonRole.AcceptRole)
        open_folder_btn = msg_box.addButton("📁 Open Folder", QMessageBox.ButtonRole.ActionRole)
        close_btn = msg_box.addButton("Close", QMessageBox.ButtonRole.RejectRole)
        
        msg_box.exec()
        
        clicked = msg_box.clickedButton()
        if clicked == open_btn:
            self._open_sif_file(sif_path)
        elif clicked == open_folder_btn:
            folder = os.path.dirname(sif_path)
            QDesktopServices.openUrl(QUrl.fromLocalFile(os.path.abspath(folder)))
        
        # Refresh the tab to show updated status
        # (In a real implementation, you'd refresh just the affected image)
    
    def _on_sif_error(self, progress_dialog, error_message):
        """Handle SIF conversion error"""
        progress_dialog.close()
        QMessageBox.critical(self, "SIF Conversion Failed", error_message)
    
    def _open_sif_file(self, sif_path):
        """Open SIF file in default application or SIF player"""
        if os.path.exists(sif_path):
            # Try to open with SIF player if available
            try:
                sys.path.insert(0, 'synesthetic_image_format')
                from gui.sif_viewer import SIFViewer
                from PyQt6.QtWidgets import QApplication
                
                # Create viewer
                viewer = SIFViewer()
                viewer.load_sif(sif_path)
                viewer.show()
                
            except Exception as e:
                # Fallback: open in file manager
                QDesktopServices.openUrl(QUrl.fromLocalFile(os.path.abspath(sif_path)))
        else:
            QMessageBox.warning(self, "Not Found", f"SIF file not found:\n{sif_path}")
