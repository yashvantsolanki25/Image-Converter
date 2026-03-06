"""Entry point for ImageStudioPro - Ultimate AI Edition"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PyQt6 import QtWidgets
from src.ui.main_window import MainWindow
from src.ui.modern_theme import apply_theme
from src.modules import (
    QuantumKnowledgeBase, 
    NeuralVisionEngine, 
    AdaptiveLearningCore,
    LanguageIntelligence,
    IntelligentAgent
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
    
    print("  ✅ Quantum Knowledge Base")
    print("  ✅ Neural Vision Engine")
    print("  ✅ Adaptive Learning Core")
    print("  ✅ Language Intelligence")
    print("  ✅ Intelligent Agent")
    
    # Create main window
    win = MainWindow()
    
    # Inject modules
    win.knowledge_base = knowledge_base
    win.vision_engine = vision_engine
    win.learning_core = learning_core
    win.language_ai = language_ai
    win.intelligent_agent = intelligent_agent
    
    print("  ✅ UI Ready")
    print("🎉 ImageStudioPro Ultimate AI Ready!\n")
    
    # Show window
    win.show()
    
    # Run app
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
