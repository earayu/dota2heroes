#!/usr/bin/env python3
"""
Dota2 Heroes Data Crawler

This script crawls hero information from the official Dota2 website API.
It fetches hero lists and detailed hero data in both English and Chinese.
"""

import json
import os
import time
from pathlib import Path
from typing import Dict, List, Optional
import requests
from urllib.parse import urljoin


class Dota2Crawler:
    """Crawler for Dota2 hero data from official API"""
    
    BASE_URL = "https://www.dota2.com/datafeed/"
    HERO_LIST_ENDPOINT = "herolist"
    HERO_DATA_ENDPOINT = "herodata"
    
    # Request headers to mimic browser behavior
    HEADERS = {
        'sec-ch-ua-platform': '"macOS"',
        'Referer': 'https://www.dota2.com/heroes',
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36',
        'Accept': 'application/json, text/plain, */*',
        'sec-ch-ua': '"Not)A;Brand";v="8", "Chromium";v="138", "Google Chrome";v="138"',
        'sec-ch-ua-mobile': '?0'
    }
    
    def __init__(self, base_dir: str = "."):
        """Initialize crawler with base directory"""
        self.base_dir = Path(base_dir)
        self.session = requests.Session()
        self.session.headers.update(self.HEADERS)
        
        # Create output directories
        self.en_dir = self.base_dir / "dataset" / "en" / "jsondata"
        self.zh_dir = self.base_dir / "dataset" / "zh" / "jsondata"
        
        self.en_dir.mkdir(parents=True, exist_ok=True)
        self.zh_dir.mkdir(parents=True, exist_ok=True)
    
    def get_hero_list(self, language: str = "english") -> Optional[List[Dict]]:
        """
        Fetch the list of all heroes
        
        Args:
            language: Language code ("english" or "schinese")
            
        Returns:
            List of hero data dictionaries or None if failed
        """
        url = f"{self.BASE_URL}{self.HERO_LIST_ENDPOINT}"
        params = {"language": language}
        
        try:
            print(f"Fetching hero list for language: {language}")
            response = self.session.get(url, params=params, timeout=30)
            response.raise_for_status()
            
            data = response.json()
            if "result" in data and "data" in data["result"]:
                heroes = data["result"]["data"]["heroes"]
                print(f"Found {len(heroes)} heroes")
                return heroes
            else:
                print(f"Unexpected response structure: {data}")
                return None
                
        except requests.exceptions.RequestException as e:
            print(f"Error fetching hero list: {e}")
            return None
        except json.JSONDecodeError as e:
            print(f"Error parsing hero list JSON: {e}")
            return None
    
    def get_hero_data(self, hero_id: int, language: str = "english") -> Optional[Dict]:
        """
        Fetch detailed data for a specific hero
        
        Args:
            hero_id: The hero's ID
            language: Language code ("english" or "schinese")
            
        Returns:
            Hero data dictionary or None if failed
        """
        url = f"{self.BASE_URL}{self.HERO_DATA_ENDPOINT}"
        params = {"language": language, "hero_id": hero_id}
        
        try:
            response = self.session.get(url, params=params, timeout=30)
            response.raise_for_status()
            
            data = response.json()
            if "result" in data and "data" in data["result"]:
                return data["result"]["data"]
            else:
                print(f"Unexpected response structure for hero {hero_id}: {data}")
                return None
                
        except requests.exceptions.RequestException as e:
            print(f"Error fetching hero {hero_id} data: {e}")
            return None
        except json.JSONDecodeError as e:
            print(f"Error parsing hero {hero_id} JSON: {e}")
            return None
    
    def save_hero_data(self, hero_data: Dict, hero_name: str, language: str):
        """
        Save hero data to JSON file
        
        Args:
            hero_data: Hero data dictionary
            hero_name: Hero name for filename
            language: Language code for directory selection
        """
        # Clean hero name for filename
        safe_name = "".join(c for c in hero_name if c.isalnum() or c in (' ', '-', '_')).rstrip()
        safe_name = safe_name.replace(' ', '_').lower()
        filename = f"{safe_name}.json"
        
        # Choose directory based on language
        if language == "english":
            filepath = self.en_dir / filename
        else:  # schinese
            filepath = self.zh_dir / filename
        
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(hero_data, f, ensure_ascii=False, indent=2)
            print(f"Saved {hero_name} data to {filepath}")
        except Exception as e:
            print(f"Error saving {hero_name} data: {e}")
    
    def crawl_all_heroes(self, languages: List[str] = None):
        """
        Crawl all heroes data for specified languages
        
        Args:
            languages: List of language codes, defaults to ["english", "schinese"]
        """
        if languages is None:
            languages = ["english", "schinese"]
        
        for language in languages:
            print(f"\n=== Crawling heroes for language: {language} ===")
            
            # Get hero list
            heroes = self.get_hero_list(language)
            if not heroes:
                print(f"Failed to get hero list for {language}")
                continue
            
            # Crawl each hero's detailed data
            for i, hero in enumerate(heroes, 1):
                hero_id = hero.get("id")
                hero_name = hero.get("name_english_loc", hero.get("name_loc", f"hero_{hero_id}"))
                
                print(f"[{i}/{len(heroes)}] Crawling {hero_name} (ID: {hero_id})")
                
                # Get detailed hero data
                hero_data = self.get_hero_data(hero_id, language)
                if hero_data:
                    self.save_hero_data(hero_data, hero_name, language)
                else:
                    print(f"Failed to get data for {hero_name}")
                
                # Add small delay to be respectful to the server
                time.sleep(0.5)
            
            print(f"Completed crawling for {language}")
    
    def crawl_single_hero(self, hero_id: int, languages: List[str] = None):
        """
        Crawl data for a single hero
        
        Args:
            hero_id: The hero's ID
            languages: List of language codes, defaults to ["english", "schinese"]
        """
        if languages is None:
            languages = ["english", "schinese"]
        
        for language in languages:
            print(f"Crawling hero {hero_id} for language: {language}")
            hero_data = self.get_hero_data(hero_id, language)
            
            if hero_data:
                hero_name = hero_data.get("name_english_loc", hero_data.get("name_loc", f"hero_{hero_id}"))
                self.save_hero_data(hero_data, hero_name, language)
            else:
                print(f"Failed to get data for hero {hero_id}")


def main():
    """Main function to run the crawler"""
    print("Dota2 Heroes Data Crawler")
    print("=" * 30)
    
    # Initialize crawler
    crawler = Dota2Crawler()
    
    # Crawl all heroes in both languages
    crawler.crawl_all_heroes()
    
    print("\n✅ Crawling completed!")
    print(f"English data saved to: {crawler.en_dir}")
    print(f"Chinese data saved to: {crawler.zh_dir}")


if __name__ == "__main__":
    main()

