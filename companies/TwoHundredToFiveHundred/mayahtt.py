

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
from datetime import datetime

url = "https://jobs.mayahtt.com/careers/78191-En?country%5B0%5D=Canada"

def clean_text(tag):
	if not tag:
		return ""
	text = tag.get_text(separator=" ", strip=True)
	return ' '.join(text.split())

def fetch_recent_MayaHTT_jobs(driver: WebDriver) -> list:
	driver.get(url)
	WebDriverWait(driver, 15).until(
		EC.presence_of_element_located((By.CSS_SELECTOR, "a.sc-uJMKN"))
	)
	html = driver.page_source
	soup = BeautifulSoup(html, "html.parser")
	jobs = []
	for a in soup.select("a.sc-uJMKN"):
		job_url = a.get("href", "")
		if job_url and not job_url.startswith("http"):
			job_url = "https://jobs.mayahtt.com" + job_url
		row_divs = a.select("div.row > div")
		# Defensive: the order is: title, 'Department', department, 'Location', location, 'Country', country, 'Date Posted', date
		title = clean_text(row_divs[0]) if len(row_divs) > 0 else ""
		department = clean_text(row_divs[2]) if len(row_divs) > 2 else ""
		location = clean_text(row_divs[4]) if len(row_divs) > 4 else ""
		country = clean_text(row_divs[6]) if len(row_divs) > 6 else ""
		posted_date = clean_text(row_divs[8]) if len(row_divs) > 8 else ""
		jobs.append({
			"posted_date": posted_date,
			"company": "Maya HTT",
			"location": location,
			"country": country,
			"department": department,
			"job": title,
			"url": job_url
		})
	print(jobs)
	return jobs