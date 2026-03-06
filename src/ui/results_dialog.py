"""
Results Dialog - Display intelligent agent results with all links and information
Modern, beautiful design for Gen AI app
"""

from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QTextBrowser, 
                             QPushButton, QTabWidget, QWidget, QLabel, QScrollArea,
                             QMessageBox, QFrame)
from PyQt6.QtCore import Qt, QUrl
from PyQt6.QtGui import QPixmap, QDesktopServices, QFont
import os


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
        """Create web sources tab with clickable links"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        browser = QTextBrowser()
        browser.setOpenExternalLinks(True)
        
        html = "<h2>🌐 All Web Sources</h2>"
        
        # Official sources first
        web_info = self.result.get('web_info', {})
        results = web_info.get('results', [])
        
        official = [r for r in results if r.get('priority_score', 0) >= 80]
        other = [r for r in results if r.get('priority_score', 0) < 80]
        
        if official:
            html += "<h3>🏛️  Official & Trusted Sources</h3>"
            html += "<table border='1' cellpadding='5' style='width:100%; border-collapse: collapse;'>"
            html += "<tr><th>Title</th><th>Source</th><th>Score</th></tr>"
            
            for r in official:
                html += f"<tr>"
                html += f"<td><a href='{r['url']}'>{r['title']}</a></td>"
                html += f"<td>{r['source'].upper()}</td>"
                html += f"<td>{r.get('priority_score', 0):.1f}</td>"
                html += f"</tr>"
                if r.get('snippet'):
                    html += f"<tr><td colspan='3'><small>{r['snippet'][:200]}...</small></td></tr>"
            
            html += "</table><br>"
        
        if other:
            html += "<h3>🌐 Other Web Sources</h3>"
            html += "<ul>"
            for r in other:
                html += f"<li><a href='{r['url']}'>{r['title']}</a> "
                html += f"({r['source']}, Score: {r.get('priority_score', 0):.1f})</li>"
            html += "</ul>"
        
        browser.setHtml(html)
        layout.addWidget(browser)
        widget.setLayout(layout)
        return widget
    
    def _create_images_tab(self) -> QWidget:
        """Create images tab"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        
        content = QWidget()
        content_layout = QVBoxLayout()
        
        images = self.result.get('images', [])
        
        for i, img_data in enumerate(images):
            # Image info
            info_label = QLabel(f"<h3>Image {i+1}</h3>")
            content_layout.addWidget(info_label)
            
            # Display image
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
                
                img_label = QLabel()
                img_label.setPixmap(pixmap)
                content_layout.addWidget(img_label)
            except Exception as e:
                error_label = QLabel(f"Error loading image: {e}")
                content_layout.addWidget(error_label)
            
            # Analysis
            analysis = img_data.get('analysis', {})
            if analysis:
                analysis_text = f"<b>Analysis:</b><br>"
                analysis_text += f"Emotion: {analysis.get('emotion', {}).get('primary', 'N/A')}<br>"
                analysis_text += f"Mood: {analysis.get('semantic', {}).get('mood', 'N/A')}<br>"
                analysis_text += f"Category: {analysis.get('semantic', {}).get('likely_category', 'N/A')}"
                
                analysis_label = QLabel(analysis_text)
                content_layout.addWidget(analysis_label)
            
            content_layout.addWidget(QLabel("<hr>"))
        
        content.setLayout(content_layout)
        scroll.setWidget(content)
        layout.addWidget(scroll)
        
        widget.setLayout(layout)
        return widget
    
    def _create_audio_tab(self) -> QWidget:
        """Create audio tab"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        browser = QTextBrowser()
        browser.setOpenExternalLinks(True)
        
        html = "<h2>🔊 Generated Audio</h2>"
        
        audio_data = self.result.get('audio', [])
        
        for i, audio in enumerate(audio_data, 1):
            html += f"<h3>Audio {i}</h3>"
            html += f"<p><b>Description:</b> {audio.get('description', 'N/A')}</p>"
            html += f"<p><b>Format:</b> {audio.get('format', 'N/A')}</p>"
            html += f"<p><b>Duration:</b> {audio.get('duration', 0):.1f} seconds</p>"
            
            if audio.get('audio_file'):
                html += f"<p><b>File:</b> <a href='file://{os.path.abspath(audio['audio_file'])}'>{audio['audio_file']}</a></p>"
                
                # Add play button info
                html += f"<p><i>Click the file link above to open in your default audio player</i></p>"
            
            # Sound profile
            if audio.get('sound_profile'):
                profile = audio['sound_profile']
                html += f"<p><b>Sound Profile:</b></p>"
                html += f"<ul>"
                html += f"<li>Base Frequency: {profile.get('base_frequency', 0):.1f} Hz</li>"
                html += f"<li>Harmonics: {len(profile.get('harmonics', []))} frequencies</li>"
                html += f"<li>Emotion: {profile.get('overall_emotion', 'N/A')}</li>"
                html += f"<li>Mood: {profile.get('mood', 'N/A')}</li>"
                html += f"<li>Areas Analyzed: {len(profile.get('areas', []))}</li>"
                html += f"</ul>"
            
            html += "<hr>"
        
        browser.setHtml(html)
        layout.addWidget(browser)
        
        # Add button to play all
        if any(a.get('audio_file') for a in audio_data):
            play_btn = QPushButton("🎵 Open Audio Folder")
            play_btn.clicked.connect(self._open_audio_folder)
            layout.addWidget(play_btn)
        
        widget.setLayout(layout)
        return widget
    
    def _create_data_tab(self) -> QWidget:
        """Create raw data tab"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        browser = QTextBrowser()
        
        # Show raw summary
        summary = self.result.get('summary', 'No summary available')
        browser.setPlainText(summary)
        
        layout.addWidget(browser)
        widget.setLayout(layout)
        return widget
    
    def _format_summary_html(self) -> str:
        """Format summary as HTML"""
        html = "<html><body style='font-family: Arial, sans-serif;'>"
        
        html += f"<h1>📊 {self.result['subject']}</h1>"
        
        # Quick stats
        html += "<div style='background: #f0f0f0; padding: 10px; border-radius: 5px;'>"
        html += "<h3>Quick Statistics</h3>"
        html += f"<p>✅ Total Sources: {len(self.result.get('web_info', {}).get('results', []))}</p>"
        html += f"<p>✅ Images: {len(self.result.get('images', []))}</p>"
        html += f"<p>✅ Audio Files: {len(self.result.get('audio', []))}</p>"
        html += f"<p>✅ Storage ID: {self.result.get('storage_id', 'N/A')}</p>"
        html += "</div><br>"
        
        # Top sources
        web_info = self.result.get('web_info', {})
        results = web_info.get('results', [])
        
        if results:
            html += "<h3>🏛️  Top Sources</h3>"
            html += "<ol>"
            for r in results[:5]:
                html += f"<li><a href='{r['url']}'>{r['title']}</a> ({r['source']})</li>"
            html += "</ol>"
        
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
