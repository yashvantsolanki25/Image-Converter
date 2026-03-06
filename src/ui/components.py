"""Professional UI components and styling."""

from PyQt6 import QtWidgets, QtGui, QtCore
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor, QFont


class ModernStyle:
    """Modern dark theme styling."""

    @staticmethod
    def get_stylesheet() -> str:
        return """
            QMainWindow {
                background-color: #1e1e1e;
            }
            QMenuBar {
                background-color: #252525;
                color: #ffffff;
                border-bottom: 1px solid #3d3d3d;
            }
            QMenuBar::item:selected {
                background-color: #3d3d3d;
            }
            QMenu {
                background-color: #252525;
                color: #ffffff;
                border: 1px solid #3d3d3d;
            }
            QMenu::item:selected {
                background-color: #0078d4;
            }
            QPushButton {
                background-color: #0078d4;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #1084d7;
            }
            QPushButton:pressed {
                background-color: #005a9e;
            }
            QLineEdit, QTextEdit {
                background-color: #2d2d2d;
                color: #ffffff;
                border: 1px solid #3d3d3d;
                padding: 6px;
                border-radius: 3px;
            }
            QLabel {
                color: #ffffff;
            }
            QProgressBar {
                background-color: #2d2d2d;
                border: 1px solid #3d3d3d;
                border-radius: 3px;
            }
            QProgressBar::chunk {
                background-color: #0078d4;
            }
        """


class AnalysisPanel(QtWidgets.QDockWidget):
    """Side panel for showing analysis results."""

    def __init__(self):
        super().__init__("Analysis Results")
        self.setMinimumWidth(300)
        
        widget = QtWidgets.QWidget()
        layout = QtWidgets.QVBoxLayout()
        
        # Title
        title = QtWidgets.QLabel("Image Analysis")
        font = QFont()
        font.setPointSize(12)
        font.setBold(True)
        title.setFont(font)
        layout.addWidget(title)
        
        # Analysis text
        self.analysis_text = QtWidgets.QTextEdit()
        self.analysis_text.setReadOnly(True)
        layout.addWidget(self.analysis_text)
        
        # Buttons
        button_layout = QtWidgets.QHBoxLayout()
        self.save_btn = QtWidgets.QPushButton("Save Analysis")
        self.export_btn = QtWidgets.QPushButton("Export")
        button_layout.addWidget(self.save_btn)
        button_layout.addWidget(self.export_btn)
        layout.addLayout(button_layout)
        
        widget.setLayout(layout)
        self.setWidget(widget)

    def set_analysis(self, text: str):
        self.analysis_text.setText(text)


class ToolPanel(QtWidgets.QDockWidget):
    """Side panel with advanced tools."""

    def __init__(self):
        super().__init__("Advanced Tools")
        self.setMinimumWidth(280)
        
        widget = QtWidgets.QWidget()
        layout = QtWidgets.QVBoxLayout()
        
        # Tool buttons
        tools = [
            ("🤖 AI Analysis", "run_ai_analysis"),
            ("🧠 Deep Learning", "deep_learning"),
            ("🔍 Pattern Search", "pattern_search"),
            ("💾 Save Analysis", "save_analysis"),
            ("📊 Show Graphs", "show_graphs"),
            ("🌐 Web Scrape", "web_scrape"),
            ("⚙️ Settings", "settings"),
        ]
        
        for label, action in tools:
            btn = QtWidgets.QPushButton(label)
            btn.setMinimumHeight(40)
            btn.setObjectName(action)
            layout.addWidget(btn)
        
        layout.addStretch()
        widget.setLayout(layout)
        self.setWidget(widget)
