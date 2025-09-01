# Dota2 Heroes Data Crawler

A Python-based web crawler to fetch Dota2 hero information from the official Dota2 website API and extract hero background stories in both English and Chinese.

## Features

- 🕷️ **Web Crawler**: Fetches hero data from official Dota2 API
- 🌐 **Multi-language Support**: Supports both English and Chinese
- 📊 **Complete Dataset**: All 126 heroes with detailed information
- 📝 **Clean Text Extraction**: Extracts and formats hero background stories
- 🔧 **Easy to Use**: Simple command-line interface

## Project Structure

```
dota2heroes/
├── dataset/
│   ├── en/
│   │   ├── jsondata/          # English hero JSON data (126 files)
│   │   └── hero_history/      # English hero background stories (126 files)
│   └── zh/
│       ├── jsondata/          # Chinese hero JSON data (126 files)
│       └── hero_history/      # Chinese hero background stories (126 files)
├── src/
│   ├── dota2_crawler.py       # Main crawler script
│   └── extract_hero_history.py # History extractor script
├── run_crawler.py             # Crawler runner
├── extract_history.py         # History extractor runner
└── README.md
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/earayu/dota2heroes.git
cd dota2heroes
```

2. Install dependencies using uv:
```bash
uv sync
```

## Usage

### 1. Crawl Hero Data

To fetch all hero data from the official Dota2 API:

```bash
uv run python run_crawler.py
```

This will:
- Fetch hero lists for both English and Chinese
- Download detailed information for each hero
- Save JSON files to `dataset/{language}/jsondata/`

### 2. Extract Hero Background Stories

To extract clean background stories from the JSON data:

```bash
uv run python extract_history.py
```

This will:
- Parse JSON files and extract `name_loc` and `bio_loc` fields
- Clean HTML tags and formatting
- Generate text files in format: `{hero_name}_hero_history.txt`
- Save to `dataset/{language}/hero_history/`

## Data Sources

The crawler fetches data from official Dota2 API endpoints:

- **Hero List**: `https://www.dota2.com/datafeed/herolist?language={language}`
- **Hero Details**: `https://www.dota2.com/datafeed/herodata?language={language}&hero_id={id}`

## File Formats

### JSON Data
Complete hero information including stats, abilities, and background stories.

### Background Story Files
Simple text format:
```
{Hero Name}'s Background Story
{Clean background story text...}
```

Example:
```
Alchemist's Background Story
The sacred science of Chymistry was a Darkbrew family tradition, but no Darkbrew had ever shown the kind of creativity, ambition, and recklessness of young Razzil...
```

## Dependencies

- Python 3.8+
- requests
- uv (for dependency management)

## Contributing

Feel free to submit issues and enhancement requests!

## License

This project is for educational and research purposes only. All Dota2 content belongs to Valve Corporation.
