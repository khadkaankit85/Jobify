from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
from datetime import datetime, timedelta

url = "https://workforcenow.adp.com/mascsr/default/mdf/recruitment/recruitment.html?cid=1813b5f5-505e-4c90-9c6f-49f292293ac6&ccId=19000101_000001&lang=en_CA"

def clean_text(tag):
	if not tag:
		return ""
	text = tag.get_text(separator=" ", strip=True)
	return ' '.join(text.split())

def fetch_recent_EmpireLife_jobs(driver: WebDriver) -> list:
	driver.get(url)
	WebDriverWait(driver, 15).until(
		EC.presence_of_element_located((By.CSS_SELECTOR, "div.current-openings-item"))
	)
	html = driver.page_source
	soup = BeautifulSoup(html, "html.parser")
	jobs = []
	now = datetime.now()
	for div in soup.select("div.current-openings-item"):
		# Title
		title_tag = div.select_one(".current-openings-details sdf-link")
		title = clean_text(title_tag) if title_tag else ""
		# URL (not available, so fallback to #)
		# Location
		location_tag = div.select_one(".current-opening-location-item span")
		location = clean_text(location_tag) if location_tag else ""
		# Posted date
		posted_tag = div.select_one(".current-opening-post-date")
		posted_date = clean_text(posted_tag) if posted_tag else ""
		# Job type
		type_tag = div.select_one(".current-opening-worker-catergory")
		job_type = clean_text(type_tag) if type_tag else ""
		jobs.append({
			"posted_date": posted_date,
			"company": "Empire Life",
			"location": location,
			"job": title,
			"type": job_type,
			"url": url
		})
	print(jobs)
	return jobs