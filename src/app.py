"""Entry point for ImageStudioPro - Ultimate AI Edition"""

import sys
import os

# Add current directory to path for proper imports
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.insert(0, parent_dir)

from PyQt6 import QtWidgets
from ui.main_window import MainWindow
from ui.modern_theme import apply_theme
from modules import (
    QuantumKnowledgeBase, 
    NeuralVisionEngine, 
    AdaptiveLearningCore,
    LanguageIntelligence,
    IntelligentAgent,
    QAEngine
)


def main():
    # Create Qt app
    app = QtWidgets.QApplication(sys.argv)
    
    # Apply modern theme
    apply_theme(app, 'cyber_blue')
    
    # Initialize core modules
    print("🚀 Initializing ImageStudioPro Ultimate AI...")
    knowledge_base = QuantumKnowledgeBase()
    vision_engine = NeuralVisionEngine()
    learning_core = AdaptiveLearningCore()
    language_ai = LanguageIntelligence()
    
    # Create intelligent agent
    intelligent_agent = IntelligentAgent(
        language_ai,
        vision_engine,
        knowledge_base,
        learning_core
    )
    
    # Create Q&A engine
    qa_engine = QAEngine(
        language_ai,
        knowledge_base,
        intelligent_agent
    )
    
    print("  ✅ Quantum Knowledge Base")
    print("  ✅ Neural Vision Engine")
    print("  ✅ Adaptive Learning Core")
    print("  ✅ Language Intelligence")
    print("  ✅ Intelligent Agent")
    print("  ✅ Q&A Engine")
    
    # Create main window
    win = MainWindow()
    
    # Inject modules
    win.knowledge_base = knowledge_base
    win.vision_engine = vision_engine
    win.learning_core = learning_core
    win.language_ai = language_ai
    win.intelligent_agent = intelligent_agent
    win.qa_engine = qa_engine
    
    print("  ✅ UI Ready")
    print("🎉 ImageStudioPro Ultimate AI Ready!\n")
    
    # Show window
    win.show()
    
    # Run app
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
