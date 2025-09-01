#!/usr/bin/env python3
"""
Extract Hero History Script

This script extracts name_loc and bio_loc from hero JSON data files
and creates individual hero history text files.
"""

import json
import re
from pathlib import Path
from typing import Dict, List


class HeroHistoryExtractor:
    """Extracts hero history information from JSON data"""
    
    def __init__(self, base_dir: str = "."):
        """Initialize extractor with base directory"""
        self.base_dir = Path(base_dir)
        
        # Source directories
        self.en_json_dir = self.base_dir / "dataset" / "en" / "jsondata"
        self.zh_json_dir = self.base_dir / "dataset" / "zh" / "jsondata"
        
        # Output directories
        self.en_history_dir = self.base_dir / "dataset" / "en" / "hero_history"
        self.zh_history_dir = self.base_dir / "dataset" / "zh" / "hero_history"
        
        # Create output directories
        self.en_history_dir.mkdir(parents=True, exist_ok=True)
        self.zh_history_dir.mkdir(parents=True, exist_ok=True)
    
    def clean_bio_text(self, bio_text: str) -> str:
        """
        Clean the biography text by removing HTML tags and formatting
        
        Args:
            bio_text: Raw biography text with HTML tags
            
        Returns:
            Cleaned text
        """
        if not bio_text:
            return ""
        
        # Remove HTML tags
        clean_text = re.sub(r'<[^>]+>', '', bio_text)
        
        # Replace HTML entities
        clean_text = clean_text.replace('&nbsp;', ' ')
        clean_text = clean_text.replace('&amp;', '&')
        clean_text = clean_text.replace('&lt;', '<')
        clean_text = clean_text.replace('&gt;', '>')
        clean_text = clean_text.replace('&quot;', '"')
        
        # Remove excessive whitespace and carriage returns
        clean_text = re.sub(r'\r\n|\r|\n', '\n', clean_text)
        clean_text = re.sub(r'\t+', ' ', clean_text)
        clean_text = re.sub(r' +', ' ', clean_text)
        clean_text = re.sub(r'\n\s*\n', '\n\n', clean_text)
        
        return clean_text.strip()
    
    def extract_hero_info(self, json_file_path: Path) -> Dict[str, str]:
        """
        Extract hero information from a JSON file
        
        Args:
            json_file_path: Path to the JSON file
            
        Returns:
            Dictionary with hero information or None if failed
        """
        try:
            with open(json_file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            if "heroes" in data and len(data["heroes"]) > 0:
                hero = data["heroes"][0]  # Get the first (and usually only) hero
                
                name_loc = hero.get("name_loc", "Unknown Hero")
                bio_loc = hero.get("bio_loc", "")
                hero_id = hero.get("id", "unknown")
                
                return {
                    "name_loc": name_loc,
                    "bio_loc": self.clean_bio_text(bio_loc),
                    "hero_id": hero_id
                }
            else:
                print(f"No hero data found in {json_file_path}")
                return None
                
        except Exception as e:
            print(f"Error reading {json_file_path}: {e}")
            return None
    
    def create_safe_filename(self, name_loc: str) -> str:
        """
        Create a safe filename from hero name
        
        Args:
            name_loc: Hero name
            
        Returns:
            Safe filename
        """
        # Remove or replace unsafe characters
        safe_name = re.sub(r'[<>:"/\\|?*]', '', name_loc)
        safe_name = re.sub(r'[\'"]', '', safe_name)
        safe_name = safe_name.replace(' ', '_')
        safe_name = safe_name.replace('-', '_')
        safe_name = safe_name.lower()
        
        return safe_name
    
    def save_hero_history(self, hero_info: Dict[str, str], output_dir: Path, language: str):
        """
        Save hero history to text file
        
        Args:
            hero_info: Hero information dictionary
            output_dir: Output directory
            language: Language code for header
        """
        name_loc = hero_info["name_loc"]
        bio_loc = hero_info["bio_loc"]
        hero_id = hero_info["hero_id"]
        
        # Create filename
        safe_name = self.create_safe_filename(name_loc)
        filename = f"{safe_name}_hero_history.txt"
        filepath = output_dir / filename
        
        # Create file content - with background story title
        if language == "English":
            content = f"{name_loc}'s Background Story\n"
        else:  # Chinese
            content = f"{name_loc}的背景故事\n"
        content += bio_loc + "\n"
        
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"Saved {name_loc} history to {filepath}")
        except Exception as e:
            print(f"Error saving {name_loc} history: {e}")
    
    def process_language_directory(self, json_dir: Path, output_dir: Path, language: str):
        """
        Process all JSON files in a language directory
        
        Args:
            json_dir: Directory containing JSON files
            output_dir: Output directory for history files
            language: Language code
        """
        if not json_dir.exists():
            print(f"Directory {json_dir} does not exist")
            return
        
        json_files = list(json_dir.glob("*.json"))
        if not json_files:
            print(f"No JSON files found in {json_dir}")
            return
        
        print(f"\nProcessing {len(json_files)} files for {language}...")
        
        success_count = 0
        for json_file in sorted(json_files):
            hero_info = self.extract_hero_info(json_file)
            if hero_info:
                self.save_hero_history(hero_info, output_dir, language)
                success_count += 1
        
        print(f"Successfully processed {success_count}/{len(json_files)} files for {language}")
    
    def extract_all_heroes(self):
        """Extract hero histories for all languages"""
        print("Hero History Extractor")
        print("=" * 30)
        
        # Process English files
        print("\n=== Processing English Heroes ===")
        self.process_language_directory(self.en_json_dir, self.en_history_dir, "English")
        
        # Process Chinese files
        print("\n=== Processing Chinese Heroes ===")
        self.process_language_directory(self.zh_json_dir, self.zh_history_dir, "Chinese")
        
        print(f"\n✅ Extraction completed!")
        print(f"English history files saved to: {self.en_history_dir}")
        print(f"Chinese history files saved to: {self.zh_history_dir}")


def main():
    """Main function to run the extractor"""
    extractor = HeroHistoryExtractor()
    extractor.extract_all_heroes()


if __name__ == "__main__":
    main()
