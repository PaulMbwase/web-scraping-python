# Web Scraping Project
Learning web scraping with Ryan Mitchell's "Web Scraping with Python" (3rd Edition)

## Project Structure
web-scraping-python/
├── data/          # scraped output
├── notebooks/     # exploration notebooks
├── scrapers/      # finalized scripts
└── requirements.txt

## Setup
1. Clone the repo
2. Create virtual environment
    python -m venv scraping-env
3. Activate it
    scraping-env\Scripts\activate  # Windows
    source scraping-env/bin/activate  # Mac/Linux
4. Install dependencies
    pip install -r requirements.txt

## Libraries Used
- urllib — low-level HTTP requests
- requests — HTTP requests
- BeautifulSoup4 (bs4) — HTML parsing
- re — regular expressions
- Scrapy — large scale scraping
- Selenium — dynamic/JS pages
- Pandas — data manipulation
- pymysql — MySQL database connection
- SQLAlchemy — database ORM
- threading — multithreaded crawling
- multiprocess — multiprocess crawling (notebook-friendly)
- queue — thread-safe data sharing
- PySocks — Tor proxy routing
- nltk — natural language processing
- pytesseract — image to text (OCR)
- Pillow — image processing

## Progress

### Part I - Building Scrapers
- [x] Chapter 1 - How the Internet Works
- [x] Chapter 2 - The Legalities and Ethics of Web Scraping
- [x] Chapter 3 - Applications of Web Scraping
- [x] Chapter 4 - Writing Your First Web Scraper
- [x] Chapter 5 - Advanced HTML Parsing
- [x] Chapter 6 - Writing Web Crawlers
- [x] Chapter 7 - Web Crawling Models
- [x] Chapter 8 - Scrapy

### Part II - Advanced Scraping
- [x] Chapter 9 - Storing Data
- [x] Chapter 10 - Reading Documents
- [x] Chapter 11 - Cleaning Data
- [x] Chapter 12 - Natural Language Processing
- [x] Chapter 13 - Forms and Logins
- [x] Chapter 14 - Scraping JavaScript
- [x] Chapter 15 - Scraping Through APIs
- [x] Chapter 16 - Image Processing and Text Recognition
- [x] Chapter 17 - Avoiding Scraping Traps
- [x] Chapter 18 - Testing Your Website with Scrapers
- [x] Chapter 19 - Web Scraping in Parallel
- [x] Chapter 20 - Web Scraping Proxies