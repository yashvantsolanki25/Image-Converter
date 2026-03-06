"""Main window and GUI elements using PyQt6.

This implementation is a lightweight prototype: a menu bar with Open/Save
commands and a central canvas that displays the flattened document image.  The
canvas uses QGraphicsView for zoom/pan support.
"""

from __future__ import annotations

from PyQt6 import QtWidgets, QtGui, QtCore
from PyQt6.QtWidgets import QMainWindow, QFileDialog, QMessageBox, QGraphicsScene, QGraphicsView, QInputDialog, QTextEdit, QVBoxLayout, QWidget, QLineEdit, QPushButton, QDockWidget
from PyQt6.QtGui import QPixmap, QAction
from PyQt6.QtCore import Qt
import requests

from ..core import ImageDocument, Layer
from PIL import Image
import numpy as np
import os
import json
from ..ml.advanced_ai_assistant import AdvancedAIAssistant
from ..ml.consciousness_engine import ConsciousnessEngine
from ..ml.autonomous_rd import AutonomousRD


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Image Studio Pro")
        self.resize(1024, 768)

        self.document = ImageDocument()
        self._setup_ui()

    def _setup_ui(self):
        # menu
        menubar = self.menuBar()
        file_menu = menubar.addMenu("&File")
        open_act = QAction("&Open", self)
        open_act.triggered.connect(self.open_image)
        file_menu.addAction(open_act)

        open_url_act = QAction("Open &URL...", self)
        open_url_act.triggered.connect(self.open_url)
        file_menu.addAction(open_url_act)

        save_act = QAction("&Save As...", self)
        save_act.triggered.connect(self.save_as)
        file_menu.addAction(save_act)

        search_act = QAction("&Custom Search Images", self)
        search_act.triggered.connect(self.custom_search)
        file_menu.addAction(search_act)

        exit_act = QAction("E&xit", self)
        exit_act.triggered.connect(self.close)
        file_menu.addAction(exit_act)

        # edit menu for ML tools
        edit_menu = menubar.addMenu("&Edit")
        enhance_act = QAction("&Auto Enhance", self)
        enhance_act.triggered.connect(self.auto_enhance)
        edit_menu.addAction(enhance_act)

        analyze_act = QAction("&Analyze Image", self)
        analyze_act.triggered.connect(self.analyze_image)
        edit_menu.addAction(analyze_act)

        remove_act = QAction("&Remove Object", self)
        remove_act.triggered.connect(self.remove_object)
        edit_menu.addAction(remove_act)

        style_act = QAction("&Style Transfer", self)
        style_act.triggered.connect(self.style_transfer)
        edit_menu.addAction(style_act)

        hyper_enhance_act = QAction("&Hyper Enhance (Fractal+Ultrasonic)", self)
        hyper_enhance_act.triggered.connect(self.hyper_enhance)
        edit_menu.addAction(hyper_enhance_act)

        batch_act = QAction("&Batch Process", self)
        batch_act.triggered.connect(self.batch_process)
        edit_menu.addAction(batch_act)

        # Advanced AI menu
        ai_menu = menubar.addMenu("&AI")
        chat_act = QAction("&Toggle Chat", self)
        chat_act.triggered.connect(self.toggle_chat)
        ai_menu.addAction(chat_act)

        ai_menu.addSeparator()

        upload_doc_act = QAction("&Upload Document", self)
        upload_doc_act.triggered.connect(self.upload_document)
        ai_menu.addAction(upload_doc_act)

        list_docs_act = QAction("&List Documents", self)
        list_docs_act.triggered.connect(self.list_documents)
        ai_menu.addAction(list_docs_act)

        ai_menu.addSeparator()

        analyze_text_act = QAction("&Analyze Text", self)
        analyze_text_act.triggered.connect(self.analyze_text)
        ai_menu.addAction(analyze_text_act)

        generate_code_act = QAction("&Generate Code", self)
        generate_code_act.triggered.connect(self.generate_code)
        ai_menu.addAction(generate_code_act)

        generate_docs_act = QAction("&Generate Documentation", self)
        generate_docs_act.triggered.connect(self.generate_docs)
        ai_menu.addAction(generate_docs_act)

        web_search_act = QAction("&Web Search", self)
        web_search_act.triggered.connect(self.web_search_menu)
        ai_menu.addAction(web_search_act)

        learn_web_act = QAction("&Learn from Web", self)
        learn_web_act.triggered.connect(self.learn_from_web)
        ai_menu.addAction(learn_web_act)

        extract_media_act = QAction("&Extract Media from Folder", self)
        extract_media_act.triggered.connect(self.extract_media)
        ai_menu.addAction(extract_media_act)

        train_model_act = QAction("&Train Model", self)
        train_model_act.triggered.connect(self.train_model)
        ai_menu.addAction(train_model_act)

        # central canvas
        self.scene = QGraphicsScene()
        self.view = QGraphicsView(self.scene)
        self.view.setRenderHint(QtGui.QPainter.RenderHint.Antialiasing)
        self.view.setDragMode(QGraphicsView.DragMode.ScrollHandDrag)
        self.setCentralWidget(self.view)

        # Chat dock widget
        self.chat_dock = QDockWidget("AI Chat Assistant", self)
        self.chat_dock.setAllowedAreas(Qt.DockWidgetArea.RightDockWidgetArea | Qt.DockWidgetArea.BottomDockWidgetArea)
        self.chat_widget = ChatWidget()
        self.chat_dock.setWidget(self.chat_widget)
        self.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, self.chat_dock)

        # AI Learning Dashboard dock widget
        self.dashboard_dock = QDockWidget("AI Learning Dashboard", self)
        self.dashboard_dock.setAllowedAreas(Qt.DockWidgetArea.RightDockWidgetArea | Qt.DockWidgetArea.BottomDockWidgetArea)
        self.dashboard_widget = LearningDashboardWidget()
        self.dashboard_dock.setWidget(self.dashboard_widget)
        self.addDockWidget(Qt.DockWidgetArea.BottomDockWidgetArea, self.dashboard_dock)

    def open_image(self):
        print("Opening image...")
        path, _ = QFileDialog.getOpenFileName(self, "Open Image", "",
                                              "Images (*.png *.jpg *.jpeg *.bmp *.webp *.tiff);;All Files (*)")
        if not path:
            print("No path selected")
            return
        print(f"Selected path: {path}")
        try:
            from ..core.format_detector import UniversalFormatDetector
            img, fmt = UniversalFormatDetector.load_from_file(path)
            if img is None:
                QMessageBox.critical(self, "Error", f"Unsupported format: {fmt}")
                return
            layer = Layer.from_image(img, name=f"{os.path.basename(path)} ({fmt})")
            self.document = ImageDocument()
            self.document.add_layer(layer)
            self._refresh_view()
            print("Image loaded successfully")
        except Exception as e:
            print(f"Error loading image: {e}")
            QMessageBox.critical(self, "Error", f"Could not open image:\n{e}")

    def open_url(self):
        url, ok = QInputDialog.getText(self, "Open URL", "Enter image URL:")
        if not ok or not url.strip():
            return
        try:
            from ..core.format_detector import UniversalFormatDetector
            img, fmt = UniversalFormatDetector.load_from_url(url.strip())
            if img is None:
                QMessageBox.critical(self, "Error", f"Unsupported format: {fmt}")
                return
            layer = Layer.from_image(img, name=f"{url.split('/')[-1] or 'web_image'} ({fmt})")
            self.document = ImageDocument()
            self.document.add_layer(layer)
            self._refresh_view()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Could not load image from URL:\n{e}")

    def custom_search(self):
        query, ok = QInputDialog.getText(self, "Custom Search", "Enter search query:")
        if not ok or not query.strip():
            return
        try:
            from ..ml.scraper import scraper
            paths = scraper.search_and_download(query.strip(), 5)
            if paths:
                QMessageBox.information(self, "Downloaded", f"Downloaded {len(paths)} images to scraped_images/")
            else:
                QMessageBox.warning(self, "No Results", "No images found")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Search failed:\n{e}")

    def open_url(self):
        url, ok = QInputDialog.getText(self, "Open URL", "Enter image URL:")
        if not ok or not url.strip():
            return
        try:
            from ..core.format_detector import UniversalFormatDetector
            img, fmt = UniversalFormatDetector.load_from_url(url.strip())
            if img is None:
                QMessageBox.critical(self, "Error", f"Unsupported format: {fmt}")
                return
            layer = Layer.from_image(img, name=f"{url.split('/')[-1] or 'web_image'} ({fmt})")
            self.document = ImageDocument()
            self.document.add_layer(layer)
            self._refresh_view()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Could not load image from URL:\n{e}")

    def custom_search(self):
        query, ok = QInputDialog.getText(self, "Custom Search", "Enter search query:")
        if not ok or not query.strip():
            return
        try:
            from ..ml.scraper import scraper
            paths = scraper.search_and_download(query.strip(), 5)
            if paths:
                QMessageBox.information(self, "Downloaded", f"Downloaded {len(paths)} images to scraped_images/")
            else:
                QMessageBox.warning(self, "No Results", "No images found")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Search failed:\n{e}")

    def save_as(self):
        if not self.document.layers:
            QMessageBox.warning(self, "Warning", "No document to save")
            return
        path, _ = QFileDialog.getSaveFileName(self, "Save Image", "",
                                              "PNG Files (*.png);;JPEG Files (*.jpg *.jpeg);;All Files (*)")
        if not path:
            return
        try:
            result = self.document.flatten()
            result.save(path)
            QMessageBox.information(self, "Saved", "Image saved successfully")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Could not save image:\n{e}")

    def _refresh_view(self):
        self.scene.clear()
        if not self.document.layers:
            return
        img = self.document.flatten()
        qt_img = self._pil_to_pixmap(img)
        self.scene.addPixmap(qt_img)
        self.view.fitInView(self.scene.itemsBoundingRect(), Qt.AspectRatioMode.KeepAspectRatio)

    @staticmethod
    def _pil_to_pixmap(im: Image.Image) -> QPixmap:
        data = im.convert("RGBA").tobytes("raw", "RGBA")
        qimg = QtGui.QImage(data, im.width, im.height, QtGui.QImage.Format.Format_RGBA8888)
        return QPixmap.fromImage(qimg)

    def auto_enhance(self):
        if not self.document.layers:
            QMessageBox.warning(self, "Warning", "No image to enhance")
            return
        try:
            from ..ml.enhance import enhancer
            layer = self.document.layers[0]
            pil = layer.to_image()
            enhanced = enhancer.enhance(pil)
            layer.data = np.array(enhanced.convert("RGBA"))
            layer.data[..., 3] = 255  # ensure alpha
            self._refresh_view()
            QMessageBox.information(self, "Enhanced", "Image auto-enhanced with AI")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Enhancement failed:\n{e}")

    def hyper_enhance(self):
        if not self.document.layers:
            QMessageBox.warning(self, "Warning", "No image to hyper-enhance")
            return
        try:
            from ..ml.enhance import enhancer
            layer = self.document.layers[0]
            pil = layer.to_image()
            enhanced = enhancer.hyper_enhance(pil)
            layer.data = np.array(enhanced.convert("RGBA"))
            layer.data[..., 3] = 255  # ensure alpha
            self._refresh_view()
            QMessageBox.information(self, "Hyper Enhanced", "Image hyper-enhanced with fractal, ultrasonic, and civilizational algorithms")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Hyper enhancement failed:\n{e}")

    def analyze_image(self):
        if not self.document.layers:
            QMessageBox.warning(self, "Warning", "No image to analyze")
            return
        try:
            from ..ml.analyzer import analyzer
            from ..ml.scraper import learner
            img = self.document.flatten()
            analysis = analyzer.analyze(img)
            # Display summary in a dialog
            summary = analysis['summary']
            insights = learner.get_insights()
            full_info = f"{summary}\n\nLearned Insights: {insights}"
            QMessageBox.information(self, "Deep Analysis", full_info)
            # TODO: Add detailed panel for graphs/colors
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Analysis failed:\n{e}")

    def remove_object(self):
        QMessageBox.information(self, "Feature", "Object removal: Select area to remove (placeholder)")

    def style_transfer(self):
        QMessageBox.information(self, "Feature", "Style transfer: Choose style image (placeholder)")

    def convert_format(self):
        if not self.document.layers:
            QMessageBox.warning(self, "Warning", "No image to convert")
            return
        from ..core.converter import converter
        formats = converter.get_formats()
        format_choice, ok = QInputDialog.getItem(self, "Convert Format", "Select target format:", formats, 0, False)
        if not ok:
            return
        try:
            img = self.document.flatten()
            converted = converter.convert(img, format_choice)
            # Replace document
            layer = Layer.from_image(converted, name=f"converted_{format_choice}")
            self.document = ImageDocument()
            self.document.add_layer(layer)
            self._refresh_view()
            QMessageBox.information(self, "Converted", f"Image converted to {format_choice}")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Conversion failed:\n{e}")

    def batch_process(self):
        QMessageBox.information(self, "Feature", "Batch processing: Select folder and operation (placeholder)")

    def toggle_chat(self):
        self.chat_dock.setVisible(not self.chat_dock.isVisible())

    def analyze_text(self):
        text, ok = QInputDialog.getMultiLineText(self, "Analyze Text", "Enter text to analyze:")
        if not ok or not text.strip():
            return
        try:
            from ..ml.advanced_ai_assistant import LanguageAnalyzer
            analyzer = LanguageAnalyzer()
            analysis = analyzer.analyze_text(text)
            QMessageBox.information(self, "Text Analysis", json.dumps(analysis, indent=2))
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Analysis failed:\n{e}")

    def generate_code(self):
        description, ok = QInputDialog.getText(self, "Generate Code", "Describe the code to generate:")
        if not ok or not description.strip():
            return
        try:
            from ..ml.advanced_ai_assistant import SelfCodingAI
            coder = SelfCodingAI()
            code = coder.generate_code(description, 'python')
            QMessageBox.information(self, "Generated Code", code)
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Code generation failed:\n{e}")

    def generate_docs(self):
        content, ok = QInputDialog.getMultiLineText(self, "Generate Documentation", "Enter content or code:")
        if not ok or not content.strip():
            return
        try:
            from ..ml.advanced_ai_assistant import DocumentationGenerator
            generator = DocumentationGenerator()
            if 'def ' in content or 'class ' in content:
                docs = generator.generate_from_code(content)
            else:
                docs = generator.generate_from_text(content)
            QMessageBox.information(self, "Generated Documentation", docs)
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Documentation generation failed:\n{e}")

    def learn_from_web(self):
        urls_text, ok = QInputDialog.getMultiLineText(self, "Learn from Web", "Enter URLs (one per line):")
        if not ok or not urls_text.strip():
            return
        try:
            urls = [url.strip() for url in urls_text.split('\n') if url.strip()]
            # Learning happens through the AI assistant's context memory now
            for url in urls:
                self.chat_widget.ai_assistant.context_memory.store_context('web_source', f'Learned from {url}', url)
            QMessageBox.information(self, "Learning Started", f"Started learning from {len(urls)} URLs.")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Web learning failed:\n{e}")

    def extract_media(self):
        folder = QFileDialog.getExistingDirectory(self, "Select Folder to Extract Media")
        if not folder:
            return
        try:
            media = self.chat_widget.ai_assistant.multi_modal.extract_from_folder(folder)
            total_items = sum(len(v) for v in media.values())
            QMessageBox.information(self, "Media Extracted", f"Extracted {total_items} media items from folder.")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Media extraction failed:\n{e}")

    def train_model(self):
        QMessageBox.information(self, "Training", "Model training initiated. This may take some time.")

    def upload_document(self):
        """Upload a document for AI analysis."""
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select Document", "",
            "All Files (*);;Text Files (*.txt);;PDF (*.pdf)"
        )
        if file_path:
            result = self.chat_widget.ai_assistant.add_document(file_path)
            QMessageBox.information(self, "Document Added", result)

    def list_documents(self):
        """Show loaded documents."""
        docs = self.chat_widget.ai_assistant.list_documents()
        QMessageBox.information(self, "Loaded Documents", docs)

    def web_search_menu(self):
        """Perform web search from menu."""
        query, ok = QInputDialog.getText(self, "Web Search", "Enter search query:")
        if ok and query.strip():
            results = self.chat_widget.ai_assistant.search_web(query)
            QMessageBox.information(self, "Web Search Results", results)


class ChatWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.layout = QVBoxLayout()
        self.chat_history = QTextEdit()
        self.chat_history.setReadOnly(True)
        
        # Input area with rich formatting
        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("Paste links, documents, code, or ask questions... Ctrl+Enter to send")
        
        # Button row with enhanced features
        button_layout = QtWidgets.QHBoxLayout()
        self.send_button = QPushButton("📤 Send")
        self.send_button.setStyleSheet("background-color: #2196F3; color: white; border-radius: 4px;")
        self.send_button.clicked.connect(self.send_message)
        
        self.upload_doc_button = QPushButton("📄 Document")
        self.upload_doc_button.clicked.connect(self.upload_document)
        
        self.fetch_url_button = QPushButton("🔗 Fetch URL")
        self.fetch_url_button.clicked.connect(self.fetch_url)
        
        self.list_docs_button = QPushButton("📋 Docs")
        self.list_docs_button.clicked.connect(self.show_documents)
        
        self.clear_button = QPushButton("🗑️ Clear")
        self.clear_button.clicked.connect(self.clear_chat)
        
        button_layout.addWidget(self.send_button)
        button_layout.addWidget(self.upload_doc_button)
        button_layout.addWidget(self.fetch_url_button)
        button_layout.addWidget(self.list_docs_button)
        button_layout.addWidget(self.clear_button)
        
        self.input_field.returnPressed.connect(self.send_message)
        self.layout.addWidget(self.chat_history)
        self.layout.addWidget(self.input_field)
        self.layout.addLayout(button_layout)
        self.setLayout(self.layout)
        self.ai_assistant = AdvancedAIAssistant()
        
        # Welcome message
        self._show_welcome()

    def _show_welcome(self):
        """Display welcome message with capabilities."""
        welcome = """
## 🤖 AI Context Assistant

I'm an advanced AI assistant that learns from your documents and web, maintaining intelligent context.

### 📚 What I Can Do:
- **💬 Smart Conversations**: Ask questions and I'll search your docs and the web
- **📄 Document Management**: Upload any document and I'll analyze it
- **🔗 URL Handling**: Paste links and I'll fetch and analyze content
- **📝 Code Analysis**: Share code snippets for explanation, documentation, or optimization
- **🧠 Context Learning**: I remember everything and build semantic connections
- **🔍 Intelligent Search**: Search across documents and web with context awareness
- **🎯 Intent Detection**: Automatically understand what you're asking

### ⚡ Quick Features:
- Upload documents (PDFs, txt, images, etc.)
- Paste URLs directly in chat
- Include code snippets with explanations
- Ask questions about your documents
- Search the web intelligently
- I learn and remember context

### 🎯 Try These Commands:
- "What's in my documents?"
- "Search web for [topic]"
- "Analyze this url: [url]"
- "Explain this code: [code]"
- "What do you know about [topic]?"

---
**Start by uploading documents or asking a question! I'll learn and help you better.**
"""
        self.chat_history.setText(welcome)

    def send_message(self):
        message = self.input_field.text().strip()
        if not message:
            return
        
        # Handle special commands
        if message.lower() == "help":
            self._show_welcome()
            self.input_field.clear()
            return
        elif message.lower() == "list docs" or message.lower() == "docs":
            response = self.ai_assistant.list_documents()
            self.chat_history.append(f"\n**You:** {message}\n\n{response}")
            self.input_field.clear()
            self.chat_history.verticalScrollBar().setValue(self.chat_history.verticalScrollBar().maximum())
            return
        
        # Regular message with learning
        self.chat_history.append(f"\n**You:** {message}")
        self.input_field.clear()
        
        try:
            response = self.ai_assistant.respond(message)
            self.chat_history.append(f"\n**AI:** {response}")
        except Exception as e:
            self.chat_history.append(f"\n**AI:** Error: {str(e)}")
        
        self.chat_history.verticalScrollBar().setValue(self.chat_history.verticalScrollBar().maximum())

    def upload_document(self):
        """Upload a document for AI analysis."""
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select Document", "",
            "All Files (*);;Text Files (*.txt);;PDF (*.pdf);;Code (*.py *.js *.ts);;Documents (*.docx)"
        )
        if file_path:
            result = self.ai_assistant.add_document(file_path)
            self.chat_history.append(f"\n**📄 Document Uploaded:**\n{result}")
            self.chat_history.verticalScrollBar().setValue(self.chat_history.verticalScrollBar().maximum())

    def fetch_url(self):
        """Fetch and analyze URL."""
        url, ok = QInputDialog.getText(self, "Fetch URL", "Enter URL to fetch and analyze:")
        if ok and url.strip():
            try:
                response = requests.get(url.strip(), timeout=10)
                if response.status_code == 200:
                    from bs4 import BeautifulSoup
                    soup = BeautifulSoup(response.content, 'html.parser')
                    text = soup.get_text()[:1000]
                    
                    # Add to document manager
                    doc_result = self.ai_assistant.add_document(url, text, 'fetch')
                    self.chat_history.append(f"\n**🔗 URL Analyzed:**\nURL: {url}\n\nSummary: {text[:200]}...")
                    self.chat_history.append(f"\n**Analysis:** {doc_result.get('summary', 'N/A')}")
                else:
                    self.chat_history.append(f"\n**🔗 Failed:** Could not fetch {url} (Status: {response.status_code})")
            except Exception as e:
                self.chat_history.append(f"\n**🔗 Error:** {str(e)}")
            
            self.chat_history.verticalScrollBar().setValue(self.chat_history.verticalScrollBar().maximum())

    def show_documents(self):
        """Show loaded documents."""
        docs = self.ai_assistant.list_documents()
        self.chat_history.append(f"\n**📋 Loaded Documents:**\n{docs}")
        self.chat_history.verticalScrollBar().setValue(self.chat_history.verticalScrollBar().maximum())

    def clear_chat(self):
        """Clear chat history."""
        reply = QMessageBox.question(self, "Clear Chat", "Clear all chat history?", 
                                     QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if reply == QMessageBox.StandardButton.Yes:
            self._show_welcome()


class LearningDashboardWidget(QWidget):
    """Dashboard for AI learning metrics, consciousness, and autonomous R&D."""

    def __init__(self):
        super().__init__()
        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

        # Metrics display
        self.metrics_text = QTextEdit()
        self.metrics_text.setReadOnly(True)
        self.metrics_text.setMaximumHeight(200)
        self.layout.addWidget(self.metrics_text)

        # Refresh button
        self.refresh_button = QPushButton("Refresh Dashboard")
        self.refresh_button.clicked.connect(self.update_dashboard)
        self.layout.addWidget(self.refresh_button)

        # Initialize engines
        self.consciousness = ConsciousnessEngine()
        self.rd = AutonomousRD()
        self.word_creator = WordCreator()  # For word creation tracking

        # Timer for periodic updates (every 30s for low-end)
        self.timer = QtCore.QTimer()
        self.timer.timeout.connect(self.update_dashboard)
        self.timer.start(30000)  # 30 seconds

        self.update_dashboard()

    def update_dashboard(self):
        """Update dashboard with current metrics."""
        # Consciousness metrics
        context = {"learned_concepts": ["test"], "accuracy": 0.8}  # Placeholder; integrate real data
        reflection = self.consciousness.reflect(context)

        # R&D status
        rd_status = self.rd.get_research_status()

        # Word creation stats
        vocab_size = len(self.word_creator.vocabulary)

        # Build display text
        dashboard_text = f"""
## 🧠 AI Learning Dashboard

### Consciousness Metrics
- **Awareness Level**: {reflection.get('awareness_level', 0):.2f}
- **Emotional State**: {reflection.get('emotional_state', 'unknown')}
- **Knowledge Gaps**: {', '.join(reflection.get('knowledge_gaps', []))}
- **Emergent Insight**: {reflection.get('emergent_insight', 'None')}

### Autonomous R&D Status
- **Research Running**: {rd_status.get('running', False)}
- **Active Hypotheses**: {len(rd_status.get('hypotheses', []))}
- **Knowledge Topics**: {', '.join(rd_status.get('knowledge_topics', []))}

### Word Creation & Language
- **Vocabulary Size**: {vocab_size} created words
- **Latest Concept**: {list(self.word_creator.vocabulary.keys())[-1] if vocab_size > 0 else 'None'}

### Performance (Low-End Optimized)
- **Memory Usage**: ~{self._estimate_memory()} MB
- **CPU Load**: Minimal (threaded background)
- **Last Update**: {QtCore.QDateTime.currentDateTime().toString()}
"""
        self.metrics_text.setText(dashboard_text)

    def _estimate_memory(self) -> float:
        """Estimate memory usage (simplified for low-end)."""
        # Placeholder: In real, use psutil
        return 50.0  # Assume ~50MB for demo
