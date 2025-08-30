
from selenium.webdriver.remote.webdriver import WebDriver
from common.scrapeConstants import DAYS_COUNT_TO_SCRAPE
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from bs4 import BeautifulSoup
from datetime import datetime, timedelta

url = "https://recruiting.ultipro.ca/JAT5000JAT/JobBoard/df50e66e-c710-4410-afdb-88066904e063/?q=&o=postedDateDesc"
job_url_base = "https://recruiting.ultipro.ca/JAT5000JAT/JobBoard/df50e66e-c710-4410-afdb-88066904e063/OpportunityDetail?opportunityId="

def clean_text(tag):
    if not tag:
        return ""
    # Get all text, strip HTML, normalize whitespace
    text = tag.get_text(separator=" ", strip=True)
    return ' '.join(text.split())

def fetch_recent_JSITelecom_jobs(driver: WebDriver) -> list:
    driver.get(url)
    # Wait for either a job card or a 'no jobs' message to appear
    WebDriverWait(driver, 15).until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, "div[data-automation='opportunity'], .no-jobs-message")
        )
    )
    html = driver.page_source
    soup = BeautifulSoup(html, "html.parser")
    jobs = []
    now = datetime.now()
    three_days_ago = now - timedelta(days=DAYS_COUNT_TO_SCRAPE)

    for div in soup.find_all("div", attrs={"data-automation": "opportunity"}):
        date_tag = div.find("small", attrs={"data-automation": "opportunity-posted-date"})
        if not date_tag:
            continue
        try:
            posted_date = datetime.strptime(date_tag.text.strip(), "%b %d, %Y")
        except Exception:
            continue
        if posted_date >= three_days_ago:
            # Extract job title
            title_tag = div.find("a", attrs={"data-automation": "job-title"})
            title = clean_text(title_tag) if title_tag else ""
            # Extract job URL
            job_url = ""
            if title_tag and title_tag.has_attr("href"):
                href = title_tag["href"]
                # Extract opportunityId from href
                import re
                match = re.search(r"opportunityId=([a-f0-9\-]+)", href, re.IGNORECASE)
                if match:
                    job_id = match.group(1)
                    job_url = job_url_base + job_id
                else:
                    # fallback: try to extract from the end of the URL if not a query param
                    match2 = re.search(r"opportunityId=([a-f0-9\-]+)", href, re.IGNORECASE)
                    if match2:
                        job_id = match2.group(1)
                        job_url = job_url_base + job_id
                    else:
                        job_url = href  # fallback to relative URL
            # Extract brief description
            desc_tag = div.find("div", attrs={"data-automation": "job-brief-description"})
            description = clean_text(desc_tag) if desc_tag else ""
            # Extract location
            location_tag = div.find("span", attrs={"data-automation": "city-state-zip-country-label"})
            location = clean_text(location_tag) if location_tag else ""
            jobs.append({
                "posted_date": posted_date.strftime("%Y-%m-%d"),
                "company": "JSI Telecom",
                "location": location,
                "job": title,
                "description": description,
                "url": job_url
            })
    print(jobs)
    return jobs
