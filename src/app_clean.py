"""
CLEAN APPLICATION ARCHITECTURE
Integrates innovative modules with clean design
"""

import sys
from PyQt6.QtWidgets import QApplication
from src.ui.main_window import MainWindow
from src.ui.modern_theme import apply_theme
from src.modules import (
    QuantumKnowledgeBase,
    NeuralVisionEngine,
    AdaptiveLearningCore
)


class ImageStudioProApp:
    """
    Main application with clean architecture
    """
    
    def __init__(self):
        # Initialize Qt Application
        self.app = QApplication(sys.argv)
        
        # Apply modern theme
        apply_theme(self.app, 'cyber_blue')
        
        # Initialize core modules
        self.knowledge_base = QuantumKnowledgeBase()
        self.vision_engine = NeuralVisionEngine()
        self.learning_core = AdaptiveLearningCore()
        
        # Initialize main window
        self.window = MainWindow()
        
        # Inject modules into window
        self.window.knowledge_base = self.knowledge_base
        self.window.vision_engine = self.vision_engine
        self.window.learning_core = self.learning_core
        
        print("🚀 ImageStudioPro initialized with clean architecture")
        print(f"  ✅ Quantum Knowledge Base")
        print(f"  ✅ Neural Vision Engine")
        print(f"  ✅ Adaptive Learning Core")
        print(f"  ✅ Modern UI Theme")
    
    def run(self):
        """Run the application"""
        self.window.show()
        return self.app.exec()


def main():
    """Main entry point"""
    app = ImageStudioProApp()
    sys.exit(app.run())


if __name__ == '__main__':
    main()
