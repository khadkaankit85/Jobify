# Jobify

Jobify is a modular, Python-based job board scraper designed to collect recent job postings from a variety of company career sites. It uses Selenium and BeautifulSoup to robustly extract job data from different platforms, including UltiPro, Workday, and custom HTML job boards.

## Project Structure
```
Jobify/
├── common/
│   └── scrapeConstants.py
├── companies/
│   ├── TwoHundredToFiveHundred/
│   │   ├── jsitelecom.py
│   │   ├── safesoftware.py
│   │   ├── redspace.py
│   │   ├── octasic.py
│   │   ├── mayahtt.py
│   ├── workday/
│   │   ├── nasdaq.py
│   │   ├── rakutenkobo.py
│   │   ├── orbis.py
│   │   ├── terant.py
│   │   └── main.py
│   ├── FiveHundredToOneThousand/
│   │   ├── empirelife.py
│   │   └── apryse.py
├── src/
│   └── main.py
├── requirements.txt
```

## Requirements
- Python 3.8+
- Google Chrome browser
- ChromeDriver (compatible with your Chrome version)

## Installation
1. Clone the repository:
   ```sh
   git clone <your-repo-url>
   cd Jobify
   ```
2. Install dependencies:
   ```sh
   pip install -r requirements.txt
   ```
3. Download the appropriate ChromeDriver for your Chrome version and ensure it is in your PATH.

## Usage
1. Open `src/main.py` and uncomment the scrapers you want to run. activate venv
2. Run the main script:
   ```sh
   .venv/bin/python -m src.main 
   ```
3. The script will print the scraped job data to the console.

## Adding a New Company Scraper
- Create a new Python file in the appropriate subfolder under `companies/`.
- Follow the pattern of existing scrapers: define a function that takes a Selenium WebDriver and returns a list of job dicts.
- Import and call your function in `src/main.py`.

## Notes
- Each scraper is tailored to the HTML structure of the target company's job board.
- Date filtering and normalization are handled per company, with shared helpers where possible.
- For best results, keep Chrome and ChromeDriver up to date.

## License
This project is provided for educational and research purposes. Please review and comply with the terms of use of each target website before scraping. If you get banned, that shall be on you not me.
