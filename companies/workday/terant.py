
from selenium.webdriver.remote.webdriver import WebDriver
from common.scrapeConstants import DAYS_COUNT_TO_SCRAPE
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
from datetime import datetime
from companies.workday.main import clean_text, get_location, get_posted_date

url = "https://tera.wd3.myworkdayjobs.com/en-US/TERANET?locations=c2ea0ef504cb0163feee5e3c710cf844"

def fetch_recent_teranet_jobs(driver: WebDriver) -> list:
	driver.get(url)
	WebDriverWait(driver, 15).until(
		EC.presence_of_element_located((By.CSS_SELECTOR, "li.css-1q2dra3 a[data-automation-id='jobTitle']"))
	)
	html = driver.page_source
	soup = BeautifulSoup(html, "html.parser")
	jobs = []
	now = datetime.now()
	for li in soup.find_all("li", class_="css-1q2dra3"):
		title_tag = li.find("a", attrs={"data-automation-id": "jobTitle"})
		title = clean_text(title_tag) if title_tag else ""
		job_url = title_tag["href"] if title_tag and title_tag.has_attr("href") else ""
		if job_url and not job_url.startswith("http"):
			job_url = "https://tera.wd3.myworkdayjobs.com" + job_url
		company = "Teranet"
		location = get_location(li)
		posted_date = get_posted_date(li, now, DAYS_COUNT_TO_SCRAPE)
		if not posted_date:
			continue
		description = ""
		jobs.append({
			"posted_date": posted_date,
			"company": company,
			"location": location,
			"job": title,
			"description": description,
			"url": job_url
		})
	print(jobs)
	return jobs