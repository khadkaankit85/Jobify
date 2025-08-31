

from selenium.webdriver.remote.webdriver import WebDriver
from common.scrapeConstants import DAYS_COUNT_TO_SCRAPE
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
from datetime import datetime, timedelta

url = "https://recruiting.ultipro.ca/SAF5000SFSW/JobBoard/1a0223b9-a8a0-4790-ab46-bf6f3606be98/?q=&o=postedDateDesc&f5=59lu4TnzrkiJlR7oP3UEBQ"
job_url_base = "https://recruiting.ultipro.ca/SAF5000SFSW/JobBoard/1a0223b9-a8a0-4790-ab46-bf6f3606be98/OpportunityDetail?opportunityId="

def clean_text(tag):
	if not tag:
		return ""
	text = tag.get_text(separator=" ", strip=True)
	return ' '.join(text.split())

def fetch_recent_SafeSoftware_jobs(driver: WebDriver) -> list:
	driver.get(url)
	WebDriverWait(driver, 15).until(
		EC.presence_of_element_located((By.CSS_SELECTOR, "div[data-automation='opportunity'], div[data-automation='no-jobs-message']"))
	)
	html = driver.page_source
	soup = BeautifulSoup(html, "html.parser")
	jobs = []
	now = datetime.now()
	days_ago = now - timedelta(days=DAYS_COUNT_TO_SCRAPE)

	for div in soup.find_all("div", attrs={"data-automation": "opportunity"}):
		# Title and URL
		title_tag = div.find("a", attrs={"data-automation": "job-title"})
		title = clean_text(title_tag) if title_tag else ""
		job_url = title_tag["href"] if title_tag and title_tag.has_attr("href") else ""
		if job_url and not job_url.startswith("http"):
			job_url = "https://recruiting.ultipro.ca" + job_url

		# Posted date
		date_tag = div.find("small", attrs={"data-automation": "opportunity-posted-date"})
		posted_date = ""
		if date_tag:
			try:
				posted_date_dt = datetime.strptime(date_tag.text.strip(), "%b %d, %Y")
				if posted_date_dt < days_ago:
					continue
				posted_date = posted_date_dt.strftime("%Y-%m-%d")
			except Exception:
				continue
		else:
			continue

		# Description
		desc_tag = div.find("div", attrs={"data-automation": "job-brief-description"})
		description = clean_text(desc_tag) if desc_tag else ""

		# Location (first visible address span)
		location = ""
		address_tag = div.find("span", attrs={"data-automation": "city-state-zip-country-label"})
		if address_tag:
			location = clean_text(address_tag)

		jobs.append({
			"posted_date": posted_date,
			"company": "Safe Software",
			"location": location,
			"job": title,
			"description": description,
			"url": job_url
		})
	print(jobs)
	return jobs