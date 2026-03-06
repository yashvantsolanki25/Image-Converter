#!/usr/bin/env python3
"""
ImageStudioPro Launcher
Easy launcher for the application
"""

import sys
import os

# Ensure we're in the right directory
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Add to path
sys.path.insert(0, '.')

# Import and run
from src.app import main

if __name__ == "__main__":
    main()
