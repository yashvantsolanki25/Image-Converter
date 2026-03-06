"""
Q&A Dialog - Interactive Question Answering Interface
"""

from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QTextEdit, 
                             QLineEdit, QPushButton, QLabel, QFrame, QScrollArea, QMessageBox)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont


class QADialog(QDialog):
    """Beautiful Q&A interface for asking questions"""
    
    def __init__(self, qa_engine, parent=None):
        super().__init__(parent)
        self.qa_engine = qa_engine
        self.last_full_result = None  # Store last full result for viewing
        self.setWindowTitle("🤖 Ask Me Anything")
        self.resize(900, 700)
        
        # Modern styling
        self.setStyleSheet("""
            QDialog {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #0f0c29, stop:0.5 #302b63, stop:1 #24243e);
            }
            QLabel {
                color: #e0e0e0;
            }
            QTextEdit {
                background-color: #1a1a2e;
                color: #e0e0e0;
                border: 2px solid #3a3a5e;
                border-radius: 8px;
                padding: 15px;
                font-size: 11pt;
            }
            QLineEdit {
                background-color: #2a2a3e;
                color: #e0e0e0;
                border: 2px solid #3a3a5e;
                border-radius: 8px;
                padding: 12px;
                font-size: 12pt;
            }
            QLineEdit:focus {
                border: 2px solid #00d2ff;
            }
            QPushButton {
                background-color: #0f4c75;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 12px 24px;
                font-size: 11pt;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #1b6ca8;
            }
            QPushButton:pressed {
                background-color: #0a3d5f;
            }
        """)
        
        self._setup_ui()
    
    def _setup_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Title
        title = QLabel("🤖 Ask Me Anything")
        title_font = QFont()
        title_font.setPointSize(18)
        title_font.setBold(True)
        title.setFont(title_font)
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("color: #00d2ff; padding: 10px;")
        layout.addWidget(title)
        
        # Subtitle
        subtitle = QLabel("I can answer ANY question - technical, factual, how-to, and more!")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setStyleSheet("color: #bbdefb; font-size: 11pt;")
        layout.addWidget(subtitle)
        
        # Conversation area
        conv_label = QLabel("💬 Conversation:")
        conv_label.setStyleSheet("color: #00d2ff; font-weight: bold; font-size: 12pt;")
        layout.addWidget(conv_label)
        
        self.conversation = QTextEdit()
        self.conversation.setReadOnly(True)
        self.conversation.setPlaceholderText("Your conversation will appear here...")
        layout.addWidget(self.conversation)
        
        # Question input
        input_label = QLabel("❓ Your Question:")
        input_label.setStyleSheet("color: #00d2ff; font-weight: bold; font-size: 12pt;")
        layout.addWidget(input_label)
        
        self.question_input = QLineEdit()
        self.question_input.setPlaceholderText("Type your question here... (Press Enter to ask)")
        self.question_input.returnPressed.connect(self.ask_question)
        layout.addWidget(self.question_input)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        ask_btn = QPushButton("🚀 Ask Question")
        ask_btn.clicked.connect(self.ask_question)
        button_layout.addWidget(ask_btn)
        
        # View full results button
        self.view_results_btn = QPushButton("📊 View Full Results")
        self.view_results_btn.setEnabled(False)
        self.view_results_btn.setStyleSheet("""
            QPushButton {
                background-color: #6a1b9a;
            }
            QPushButton:hover {
                background-color: #8e24aa;
            }
            QPushButton:disabled {
                background-color: #424242;
                color: #757575;
            }
        """)
        self.view_results_btn.clicked.connect(self.view_full_results)
        button_layout.addWidget(self.view_results_btn)
        
        clear_btn = QPushButton("🗑️ Clear")
        clear_btn.setStyleSheet("""
            QPushButton {
                background-color: #d32f2f;
            }
            QPushButton:hover {
                background-color: #f44336;
            }
        """)
        clear_btn.clicked.connect(self.clear_conversation)
        button_layout.addWidget(clear_btn)
        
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
        
        # Example questions
        examples_frame = QFrame()
        examples_frame.setStyleSheet("""
            QFrame {
                background: rgba(42, 42, 62, 0.5);
                border: 2px solid #3a3a5e;
                border-radius: 8px;
                padding: 10px;
            }
        """)
        examples_layout = QVBoxLayout()
        
        examples_title = QLabel("💡 Example Questions:")
        examples_title.setStyleSheet("color: #bbdefb; font-weight: bold;")
        examples_layout.addWidget(examples_title)
        
        examples = [
            "What is this app?",
            "How to use the intelligent request feature?",
            "What is machine learning?",
            "Compare Python vs JavaScript",
            "How do I create a neural network?",
            "Recommend a good programming language for beginners",
        ]
        
        for example in examples:
            example_btn = QPushButton(f"💬 {example}")
            example_btn.setStyleSheet("""
                QPushButton {
                    background-color: #6a1b9a;
                    text-align: left;
                    padding: 8px 12px;
                    font-size: 10pt;
                }
                QPushButton:hover {
                    background-color: #8e24aa;
                }
            """)
            example_btn.clicked.connect(lambda checked, q=example: self.ask_example(q))
            examples_layout.addWidget(example_btn)
        
        examples_frame.setLayout(examples_layout)
        layout.addWidget(examples_frame)
        
        self.setLayout(layout)
        
        # Welcome message
        self._show_welcome()
    
    def _show_welcome(self):
        """Show welcome message"""
        welcome = """
<div style='background: linear-gradient(135deg, #0f4c75 0%, #1b6ca8 100%); 
            padding: 15px; border-radius: 8px; margin: 10px 0;'>
    <h2 style='color: white; margin: 0;'>👋 Welcome to Q&A!</h2>
    <p style='color: #bbdefb; margin: 5px 0;'>
        I'm your intelligent assistant. Ask me anything and I'll provide accurate answers!
    </p>
</div>

<div style='background: #2a2a3e; padding: 10px; border-radius: 5px; margin: 10px 0;'>
    <p style='color: #e0e0e0;'><b>I can help with:</b></p>
    <ul style='color: #bbdefb;'>
        <li>Technical questions (programming, AI, etc.)</li>
        <li>How-to guides and tutorials</li>
        <li>Definitions and explanations</li>
        <li>Comparisons and recommendations</li>
        <li>Calculations and conversions</li>
        <li>Creative ideas and suggestions</li>
        <li>And much more!</li>
    </ul>
</div>

<p style='color: #00d2ff; font-weight: bold;'>💡 Try asking a question or click an example below!</p>
"""
        self.conversation.setHtml(welcome)
    
    def ask_question(self):
        """Process and answer question with full results display"""
        question = self.question_input.text().strip()
        
        if not question:
            return
        
        # Add question to conversation
        self.conversation.append(f"""
<div style='background: #0f4c75; padding: 12px; border-radius: 8px; margin: 10px 0;'>
    <p style='color: white; margin: 0;'><b>❓ You:</b> {question}</p>
</div>
""")
        
        # Clear input
        self.question_input.clear()
        
        # Get answer
        try:
            result = self.qa_engine.answer(question)
            
            # Format answer
            answer_html = f"""
<div style='background: #2e7d32; padding: 12px; border-radius: 8px; margin: 10px 0;'>
    <p style='color: white; margin: 0 0 10px 0;'><b>🤖 AI:</b></p>
    <p style='color: #c8e6c9; margin: 0; white-space: pre-wrap;'>{result['answer']}</p>
    <p style='color: #a5d6a7; font-size: 10pt; margin: 10px 0 0 0;'>
        <i>Type: {result['type'].title()} | Confidence: {result['confidence']:.0%}</i>
    </p>
</div>
"""
            
            # Add follow-up suggestions
            if result.get('follow_up'):
                answer_html += """
<div style='background: #6a1b9a; padding: 10px; border-radius: 5px; margin: 5px 0;'>
    <p style='color: white; margin: 0 0 5px 0;'><b>💡 Follow-up:</b></p>
"""
                for follow in result['follow_up']:
                    answer_html += f"<p style='color: #e1bee7; margin: 2px 0;'>• {follow}</p>"
                answer_html += "</div>"
            
            # If there are images/audio/full results, show button to view
            if result.get('full_results'):
                answer_html += """
<div style='background: #0f4c75; padding: 10px; border-radius: 5px; margin: 10px 0; text-align: center;'>
    <p style='color: white; margin: 5px 0;'><b>📊 Complete results available with images, audio, and SIF files!</b></p>
    <p style='color: #bbdefb; margin: 5px 0; font-size: 10pt;'>
        Click "View Full Results" button below to see all downloaded images (clickable to convert to SIF),
        generated audio files, and complete web sources.
    </p>
</div>
"""
                # Store result for viewing
                self.last_full_result = result.get('full_results')
                self.view_results_btn.setEnabled(True)
            
            self.conversation.append(answer_html)
            
            # Scroll to bottom
            self.conversation.verticalScrollBar().setValue(
                self.conversation.verticalScrollBar().maximum()
            )
            
        except Exception as e:
            import traceback
            error_html = f"""
<div style='background: #d32f2f; padding: 12px; border-radius: 8px; margin: 10px 0;'>
    <p style='color: white; margin: 0;'><b>❌ Error:</b> {str(e)}</p>
    <p style='color: #ffcdd2; margin: 5px 0; font-size: 9pt;'>{traceback.format_exc()}</p>
</div>
"""
            self.conversation.append(error_html)
    
    def ask_example(self, question: str):
        """Ask an example question"""
        self.question_input.setText(question)
        self.ask_question()
    
    def clear_conversation(self):
        """Clear the conversation"""
        self.conversation.clear()
        self._show_welcome()
        self.last_full_result = None
        self.view_results_btn.setEnabled(False)
    
    def view_full_results(self):
        """View full results in ResultsDialog"""
        if self.last_full_result:
            from ui.results_dialog import ResultsDialog
            dialog = ResultsDialog(self.last_full_result, self)
            dialog.exec()
        else:
            QMessageBox.information(self, "No Results", "No full results available to display.")
