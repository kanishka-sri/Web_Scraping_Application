# Interactive Web Scraping Application

## Project Overview
A Python-based web scraping application that automatically extracts quotes, authors, and tags from a website and exports the collected information into a CSV file.

## Features
- Scrape quotes from a website.
- Extract quote text, author names, and tags.
- Scrape the first page or all available pages.
- Export extracted information into a CSV file.
- Handle website connection errors.
- Interactive menu-driven interface.

## Technologies Used
- Python
- Requests
- BeautifulSoup
- CSV

## Installation

Install the required libraries:

```bash
python -m pip install requests beautifulsoup4
```

## How to Run

```bash
python web_scraper.py
```

Select an option:
1. Scrape First Page
2. Scrape All Pages
3. Exit

## Output
The extracted information is automatically saved in `quotes.csv`.

## Project Structure

```text
Web_Scraping_Application/
├── web_scraper.py
├── quotes.csv
└── README.md
```

## Author
Kanishka Sri