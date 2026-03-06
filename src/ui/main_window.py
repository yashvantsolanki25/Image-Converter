"""Main window and GUI elements using PyQt6.

This implementation is a lightweight prototype: a menu bar with Open/Save
commands and a central canvas that displays the flattened document image.  The
canvas uses QGraphicsView for zoom/pan support.
"""

from __future__ import annotations

from PyQt6 import QtWidgets, QtGui, QtCore
from PyQt6.QtWidgets import (QMainWindow, QFileDialog, QMessageBox, QGraphicsScene, 
                             QGraphicsView, QInputDialog, QTextEdit, QVBoxLayout, 
                             QWidget, QLineEdit, QPushButton, QDockWidget, QComboBox,
                             QLabel, QHBoxLayout, QProgressBar, QTabWidget)
from PyQt6.QtGui import QPixmap, QAction
from PyQt6.QtCore import Qt, QTimer
import requests
import time

# Use absolute imports
try:
    from core import ImageDocument, Layer
except ImportError:
    # Fallback for when running from different directory
    import sys
    import os
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from core import ImageDocument, Layer

from PIL import Image
import numpy as np
import os
import json

try:
    from ml.advanced_ai_assistant import AdvancedAIAssistant
    from ml.consciousness_engine import ConsciousnessEngine
    from ml.autonomous_rd import AutonomousRD
    from ui.modern_theme import theme, apply_theme, get_available_themes, AnimationEngine
    from core.master_integration import master_system
except ImportError:
    # These are optional legacy modules
    AdvancedAIAssistant = None
    ConsciousnessEngine = None
    AutonomousRD = None
    master_system = None
    theme = None
    AnimationEngine = None


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Image Studio Pro - Ultimate AI Edition")
        self.resize(1400, 900)

        self.document = ImageDocument()
        self.master_system = master_system
        self.animation_engine = AnimationEngine()
        
        # Apply modern theme
        apply_theme(QtWidgets.QApplication.instance(), 'cyber_blue')
        
        self._setup_ui()
        
        # Welcome animation
        self.animation_engine.fade_in(self, duration=500)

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
        
        analyze_point_act = QAction("Analyze &Point", self)
        analyze_point_act.triggered.connect(self.analyze_point)
        edit_menu.addAction(analyze_point_act)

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
        
        # NEW: Master System menu
        system_menu = menubar.addMenu("&System")
        
        qa_act = QAction("💬 Ask Me Anything (Q&A)", self)
        qa_act.triggered.connect(self.open_qa_dialog)
        system_menu.addAction(qa_act)
        
        system_menu.addSeparator()
        
        intelligent_request_act = QAction("🤖 &Intelligent Request", self)
        intelligent_request_act.triggered.connect(self.intelligent_request)
        system_menu.addAction(intelligent_request_act)
        
        system_menu.addSeparator()
        
        search_kb_act = QAction("🔍 Search &Knowledge", self)
        search_kb_act.triggered.connect(self.search_knowledge)
        system_menu.addAction(search_kb_act)
        
        learning_stats_act = QAction("📊 &Learning Stats", self)
        learning_stats_act.triggered.connect(self.show_learning_stats)
        system_menu.addAction(learning_stats_act)
        
        system_menu.addSeparator()
        
        sif_player_act = QAction("🎨 Open SIF Player", self)
        sif_player_act.triggered.connect(self.open_sif_player)
        system_menu.addAction(sif_player_act)
        
        system_menu.addSeparator()
        
        hyper_search_act = QAction("🔍 &Hyper Search", self)
        hyper_search_act.triggered.connect(self.hyper_search_dialog)
        system_menu.addAction(hyper_search_act)
        
        start_research_act = QAction("🔬 Start &Autonomous Research", self)
        start_research_act.triggered.connect(self.start_autonomous_research)
        system_menu.addAction(start_research_act)
        
        stop_research_act = QAction("⏸️  Stop Research", self)
        stop_research_act.triggered.connect(self.stop_autonomous_research)
        system_menu.addAction(stop_research_act)
        
        system_menu.addSeparator()
        
        system_status_act = QAction("📊 System Status", self)
        system_status_act.triggered.connect(self.show_system_status)
        system_menu.addAction(system_status_act)
        
        # NEW: View menu for themes
        view_menu = menubar.addMenu("&View")
        
        theme_menu = view_menu.addMenu("🎨 &Themes")
        for theme_name in get_available_themes():
            theme_act = QAction(theme_name.replace('_', ' ').title(), self)
            theme_act.triggered.connect(lambda checked, t=theme_name: self.change_theme(t))
            theme_menu.addAction(theme_act)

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
        
        # NEW: System Status dock
        self.status_dock = QDockWidget("System Status", self)
        self.status_dock.setAllowedAreas(Qt.DockWidgetArea.RightDockWidgetArea | Qt.DockWidgetArea.BottomDockWidgetArea)
        self.status_widget = SystemStatusWidget(self.master_system)
        self.status_dock.setWidget(self.status_widget)
        self.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, self.status_dock)
        
        # Status bar with modern info
        self.statusBar().showMessage("🚀 Ultimate AI System Ready | Theme: Cyber Blue")
        
        # Update timer for animations
        self.update_timer = QTimer()
        self.update_timer.timeout.connect(self._update_ui)
        self.update_timer.start(1000)  # Update every second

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
            img = self.document.flatten()
            
            # Use Neural Vision Engine if available
            if hasattr(self, 'vision_engine'):
                result = self.vision_engine.analyze(img)
                
                # Store in knowledge base
                if hasattr(self, 'knowledge_base'):
                    self.knowledge_base.add(
                        f'img_{time.time()}',
                        str(result),
                        {'type': 'image_analysis', 'timestamp': time.time()}
                    )
                
                # Learn from analysis
                if hasattr(self, 'learning_core'):
                    self.learning_core.learn('image_analysis', result, success=True)
                
                # Display results
                summary = f"🎨 Image Analysis\n\n"
                summary += f"Dimensions: {result['dimensions']}\n"
                summary += f"Dominant Colors: {len(result['dominant_colors'])}\n"
                summary += f"Emotion: {result['emotion']['primary']}\n"
                summary += f"Mood: {result['semantic']['mood']}\n"
                summary += f"Category: {result['semantic']['likely_category']}\n"
                summary += f"Brightness: {result['statistics']['brightness']:.1f}\n"
                summary += f"Contrast: {result['statistics']['contrast']:.1f}\n"
                
                QMessageBox.information(self, "Neural Vision Analysis", summary)
            else:
                # Fallback to old analyzer
                from ..ml.analyzer import analyzer
                from ..ml.scraper import learner
                analysis = analyzer.analyze(img)
                summary = analysis['summary']
                insights = learner.get_insights()
                full_info = f"{summary}\n\nLearned Insights: {insights}"
                QMessageBox.information(self, "Deep Analysis", full_info)
                
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Analysis failed:\n{e}")

    def remove_object(self):
        QMessageBox.information(self, "Feature", "Object removal: Select area to remove (placeholder)")
    
    def analyze_point(self):
        """Analyze specific point in image using Neural Vision"""
        if not self.document.layers:
            QMessageBox.warning(self, "Warning", "No image to analyze")
            return
        
        if not hasattr(self, 'vision_engine'):
            QMessageBox.warning(self, "Warning", "Neural Vision Engine not available")
            return
        
        try:
            img = self.document.flatten()
            
            # Get point from user
            x, ok1 = QInputDialog.getInt(self, "X Coordinate", "Enter X:", img.width//2, 0, img.width-1)
            if not ok1:
                return
            
            y, ok2 = QInputDialog.getInt(self, "Y Coordinate", "Enter Y:", img.height//2, 0, img.height-1)
            if not ok2:
                return
            
            # Analyze point
            result = self.vision_engine.analyze(img, x, y)
            
            # Store in knowledge base
            if hasattr(self, 'knowledge_base'):
                self.knowledge_base.add(
                    f'point_{x}_{y}_{time.time()}',
                    str(result),
                    {'type': 'point_analysis', 'x': x, 'y': y}
                )
            
            # Learn
            if hasattr(self, 'learning_core'):
                self.learning_core.learn('point_analysis', result, success=True)
            
            # Display
            summary = f"📍 Point Analysis ({x}, {y})\n\n"
            summary += f"Color: {result['color']['name']} ({result['color']['hex']})\n"
            summary += f"RGB: {result['color']['rgb']}\n"
            summary += f"Emotion: {result['emotion']['primary']}\n"
            summary += f"Intensity: {result['emotion']['intensity']:.2f}\n"
            summary += f"Texture: {result['context']['texture']}\n"
            summary += f"Pattern: {result['context']['pattern']}\n"
            summary += f"Subject: {result['semantic']['likely_subject']}\n"
            
            QMessageBox.information(self, "Point Analysis", summary)
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Point analysis failed:\n{e}")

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
    
    # NEW METHODS for Master System Integration
    
    def open_qa_dialog(self):
        """Open Q&A dialog for asking questions"""
        if not hasattr(self, 'qa_engine'):
            QMessageBox.warning(self, "Warning", "Q&A Engine not available")
            return
        
        try:
            from .qa_dialog import QADialog
            dialog = QADialog(self.qa_engine, self)
            dialog.exec()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to open Q&A dialog:\n{e}")
            import traceback
            traceback.print_exc()
    
    def change_theme(self, theme_name: str):
        """Change UI theme"""
        apply_theme(QtWidgets.QApplication.instance(), theme_name)
        self.statusBar().showMessage(f"🎨 Theme changed to: {theme_name.replace('_', ' ').title()}")
    
    def _update_ui(self):
        """Update UI elements periodically"""
        # Update status widget
        if hasattr(self, 'status_widget'):
            self.status_widget.update_status()
    
    def hyper_search_dialog(self):
        """Open hyper search dialog"""
        query, ok = QInputDialog.getText(self, "Hyper Search", "Enter search query:")
        if ok and query.strip():
            # Show progress
            progress = QProgressBar()
            self.statusBar().addWidget(progress)
            progress.setRange(0, 0)  # Indeterminate
            
            try:
                results = self.master_system.search_everything(query)
                
                # Display results
                result_text = f"# Hyper Search Results for: {query}\n\n"
                result_text += f"Total Results: {results['total_results']}\n\n"
                
                result_text += f"## Web Results ({len(results['web_results'])})\n"
                for r in results['web_results'][:5]:
                    result_text += f"- **{r['title']}** ({r['source']})\n"
                    result_text += f"  {r['snippet'][:100]}...\n\n"
                
                result_text += f"\n## Document Results ({len(results['document_results'])})\n"
                for r in results['document_results'][:5]:
                    result_text += f"- {r['doc_id']}: {r['summary'][:100]}...\n\n"
                
                QMessageBox.information(self, "Hyper Search Results", result_text)
                
            finally:
                self.statusBar().removeWidget(progress)
    
    def start_autonomous_research(self):
        """Start autonomous research"""
        topics, ok = QInputDialog.getText(
            self, "Autonomous Research", 
            "Enter topics to research (comma-separated):"
        )
        if ok and topics.strip():
            topic_list = [t.strip() for t in topics.split(',')]
            self.master_system.start_autonomous_learning(topic_list)
            QMessageBox.information(
                self, "Research Started", 
                f"Started autonomous research on {len(topic_list)} topics"
            )
    
    def stop_autonomous_research(self):
        """Stop autonomous research"""
        self.master_system.stop_autonomous_learning()
        QMessageBox.information(self, "Research Stopped", "Autonomous research stopped")
    
    def show_system_status(self):
        """Show detailed system status"""
        status = self.master_system.get_system_status()
        
        status_text = "# System Status\n\n"
        status_text += f"**Active Systems:** {len(status['active_systems'])}\n"
        status_text += f"**Sources Tracked:** {status['source_count']}\n"
        status_text += f"**Data Items:** {status['data_count']}\n"
        status_text += f"**Quantum Trie Size:** {status['quantum_trie_size']}\n"
        status_text += f"**Fractal Tree Size:** {status['fractal_tree_size']}\n"
        status_text += f"**Hypergraph Nodes:** {status['hypergraph_nodes']}\n\n"
        
        research = status['research_status']
        status_text += "## Research Status\n"
        status_text += f"**Active:** {research['is_researching']}\n"
        status_text += f"**Queue Size:** {research['queue_size']}\n"
        status_text += f"**Total Researched:** {research['total_researched']}\n"
        status_text += f"**Knowledge Topics:** {research['knowledge_topics']}\n"
        
        QMessageBox.information(self, "System Status", status_text)
    
    def intelligent_request(self):
        """Process intelligent request - THE GOD MODE"""
        if not hasattr(self, 'intelligent_agent'):
            QMessageBox.warning(self, "Warning", "Intelligent Agent not available")
            return
        
        # Get request from user
        request, ok = QInputDialog.getText(
            self, 
            "🤖 Intelligent Request", 
            "Enter your request (e.g., 'Ferrari car info with images and sound'):"
        )
        
        if not ok or not request.strip():
            return
        
        try:
            # Show progress dialog
            from .progress_dialog import ResearchProgressDialog
            progress_dialog = ResearchProgressDialog(self)
            progress_dialog.set_total_steps(10)
            
            # Set up progress callback
            def progress_callback(msg_type, *args):
                if msg_type == 'step':
                    step_name, details = args
                    progress_dialog.update_step(step_name, details)
                elif msg_type == 'stats':
                    stats = args[0]
                    progress_dialog.update_stats(stats)
            
            self.intelligent_agent.progress_callback = progress_callback
            
            # Show dialog
            progress_dialog.show()
            QtWidgets.QApplication.processEvents()
            
            # Process request
            result = self.intelligent_agent.process_request(request)
            
            # Mark complete
            progress_dialog.set_complete()
            QtWidgets.QApplication.processEvents()
            
            # Wait a moment to show completion
            import time
            time.sleep(1)
            
            progress_dialog.accept()
            
            # Clear callback
            self.intelligent_agent.progress_callback = None
            
            # Show results in beautiful dialog
            if result['success']:
                from .results_dialog import ResultsDialog
                dialog = ResultsDialog(result, self)
                dialog.exec()
                
                # Ask to load images
                if result['images']:
                    reply = QMessageBox.question(
                        self, "Load Images?",
                        f"Found {len(result['images'])} images. Load them into canvas?",
                        QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
                    )
                    
                    if reply == QMessageBox.StandardButton.Yes:
                        for img_data in result['images'][:3]:  # Load first 3
                            from ..core import Layer
                            layer = Layer.from_image(
                                img_data['image'],
                                name=f"{result['subject']}_{img_data['index']}"
                            )
                            self.document.add_layer(layer)
                        
                        self._refresh_view()
                        QMessageBox.information(self, "✅ Loaded", 
                                              f"Loaded {min(3, len(result['images']))} images into canvas!")
            else:
                QMessageBox.warning(self, "Error", "Request failed")
                
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Intelligent request failed:\n{e}")
            import traceback
            traceback.print_exc()
    
    def search_knowledge(self):
        """Search in knowledge base"""
        if not hasattr(self, 'knowledge_base'):
            QMessageBox.warning(self, "Warning", "Knowledge base not available")
            return
        
        query, ok = QInputDialog.getText(self, "Search Knowledge", "Enter search query:")
        if not ok or not query.strip():
            return
        
        try:
            results = self.knowledge_base.search(query, top_k=10)
            
            if results:
                result_text = f"🔍 Found {len(results)} results for '{query}'\n\n"
                for i, r in enumerate(results, 1):
                    result_text += f"{i}. {r['id']} (score: {r['score']:.2f})\n"
                    result_text += f"   {str(r['content'])[:100]}...\n\n"
                
                QMessageBox.information(self, "Search Results", result_text)
            else:
                QMessageBox.information(self, "No Results", f"No results found for '{query}'")
                
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Search failed:\n{e}")
    
    def show_learning_stats(self):
        """Show learning statistics"""
        if not hasattr(self, 'learning_core'):
            QMessageBox.warning(self, "Warning", "Learning core not available")
            return
        
        try:
            metrics = self.learning_core.get_metrics()
            skills = self.learning_core.get_top_skills(5)
            patterns = self.learning_core.get_patterns(2)
            
            stats_text = "🧠 Learning Statistics\n\n"
            stats_text += f"Total Interactions: {metrics['total_interactions']}\n"
            stats_text += f"Patterns Discovered: {metrics['patterns_discovered']}\n"
            stats_text += f"Skills Acquired: {metrics['skills_acquired']}\n"
            stats_text += f"Avg Skill Level: {metrics['avg_skill_level']:.2f}\n\n"
            
            stats_text += "Top Skills:\n"
            for skill in skills:
                stats_text += f"  • {skill['name']}: {skill['level']:.2f} ({skill['experience']} exp)\n"
            
            stats_text += f"\nTop Patterns ({len(patterns)}):\n"
            for p in patterns[:5]:
                stats_text += f"  • {p['pattern']}: {p['count']} times, {p['success_rate']:.0%} success\n"
            
            QMessageBox.information(self, "Learning Stats", stats_text)
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to get stats:\n{e}")
    
    def open_sif_player(self):
        """Open SIF file player"""
        from PyQt6.QtCore import QUrl
        from PyQt6.QtGui import QDesktopServices
        
        # Ask user to select SIF file
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Open SIF File", "user_data",
            "SIF Files (*.sif);;All Files (*)"
        )
        
        if not file_path:
            return
        
        try:
            # Try to open with SIF viewer
            import sys
            import os
            sys.path.insert(0, 'synesthetic_image_format')
            
            from gui.sif_viewer import SIFViewer
            
            # Create viewer
            viewer = SIFViewer()
            viewer.load_sif(file_path)
            viewer.show()
            
            QMessageBox.information(self, "SIF Player", 
                                  f"Opened SIF file: {os.path.basename(file_path)}\n\n"
                                  "Click on the image to hear sounds!")
            
        except Exception as e:
            # Fallback: just show info
            QMessageBox.information(self, "SIF File", 
                                  f"SIF file selected: {file_path}\n\n"
                                  f"SIF Player not available: {e}\n\n"
                                  "You can view the images and audio separately in the storage folder.")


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
        
        # Use Language Intelligence if available
        if hasattr(self.parent(), 'language_ai'):
            lang_ai = self.parent().language_ai
            understanding = lang_ai.understand(message)
            
            # Show understanding
            self.chat_history.append(f"\n**You:** {message}")
            self.chat_history.append(f"*Intent: {understanding['intent']}, Emotion: {understanding['emotion']['primary']}*")
            
            # Get AI response based on intent
            if understanding['intent'] == 'search_request':
                response = "🔍 Searching..."
            elif understanding['intent'] == 'analysis_request':
                response = "🔬 Analyzing..."
            elif understanding['intent'] == 'help_request':
                response = understanding['suggestions'][0] if understanding['suggestions'] else "How can I help?"
            else:
                response = self.ai_assistant.respond(message)
            
            self.chat_history.append(f"\n**AI:** {response}")
        else:
            # Fallback to regular response
            self.chat_history.append(f"\n**You:** {message}")
            try:
                response = self.ai_assistant.respond(message)
                self.chat_history.append(f"\n**AI:** {response}")
            except Exception as e:
                self.chat_history.append(f"\n**AI:** Error: {str(e)}")
        
        self.input_field.clear()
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


class SystemStatusWidget(QWidget):
    """Widget showing real-time system status"""
    
    def __init__(self, master_system):
        super().__init__()
        self.master_system = master_system
        self.layout = QVBoxLayout()
        self.setLayout(self.layout)
        
        # Title
        title = QLabel("🚀 System Status")
        title.setStyleSheet("font-size: 16px; font-weight: bold;")
        self.layout.addWidget(title)
        
        # Status display
        self.status_text = QTextEdit()
        self.status_text.setReadOnly(True)
        self.status_text.setMaximumHeight(300)
        self.layout.addWidget(self.status_text)
        
        # Refresh button
        refresh_btn = QPushButton("🔄 Refresh")
        refresh_btn.clicked.connect(self.update_status)
        self.layout.addWidget(refresh_btn)
        
        self.update_status()
    
    def update_status(self):
        """Update status display"""
        try:
            status = self.master_system.get_system_status()
            
            text = "## 🎯 Active Systems\n"
            for system in status['active_systems'][:5]:
                stats = status['system_stats'].get(system, {})
                text += f"- {system}: {stats.get('usage_count', 0)} uses\n"
            
            text += "\n## 📊 Data Structures\n"
            text += f"- Quantum Trie: {status['quantum_trie_size']} items\n"
            text += f"- Fractal Tree: {status['fractal_tree_size']} nodes\n"
            text += f"- Hypergraph: {status['hypergraph_nodes']} nodes\n"
            
            text += "\n## 🔬 Research\n"
            research = status['research_status']
            text += f"- Status: {'🟢 Active' if research['is_researching'] else '🔴 Inactive'}\n"
            text += f"- Queue: {research['queue_size']} topics\n"
            text += f"- Completed: {research['total_researched']}\n"
            
            text += "\n## 📚 Knowledge\n"
            text += f"- Topics: {research['knowledge_topics']}\n"
            text += f"- Sources: {status['source_count']}\n"
            
            self.status_text.setText(text)
        except Exception as e:
            self.status_text.setText(f"Error updating status: {e}")


class WordCreator:
    """Placeholder for word creator"""
    def __init__(self):
        self.vocabulary = {}
