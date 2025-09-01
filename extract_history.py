#!/usr/bin/env python3
"""
Hero History Extraction Runner

Simple script to run the hero history extractor.
"""

import sys
import os

# Add src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from extract_hero_history import main

if __name__ == "__main__":
    main()
