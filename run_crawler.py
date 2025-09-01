#!/usr/bin/env python3
"""
Dota2 Heroes Crawler Runner

Simple script to run the Dota2 heroes data crawler.
"""

import sys
import os

# Add src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from dota2_crawler import main

if __name__ == "__main__":
    main()

