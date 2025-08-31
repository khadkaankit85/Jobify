
from selenium.webdriver.remote.webdriver import WebDriver
from common.scrapeConstants import DAYS_COUNT_TO_SCRAPE
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
from datetime import datetime, timedelta

url = "https://apply.workable.com/redspace/?lng=en#jobs"
job_url_base = "https://apply.workable.com"

def clean_text(tag):
	if not tag:
		return ""
	text = tag.get_text(separator=" ", strip=True)
	return ' '.join(text.split())

def fetch_recent_REDspace_jobs(driver: WebDriver) -> list:
	driver.get(url)
	WebDriverWait(driver, 15).until(
		EC.presence_of_element_located((By.CSS_SELECTOR, "ul.styles--Qqz1P li.styles--1vo9F"))
	)
	html = driver.page_source
	soup = BeautifulSoup(html, "html.parser")
	jobs = []
	now = datetime.now()
	days_ago = now - timedelta(days=DAYS_COUNT_TO_SCRAPE)

	for li in soup.select("ul.styles--Qqz1P li.styles--1vo9F"):
		# Title and URL
		title_tag = li.find("h3", class_="styles--3TJHk")
		title = clean_text(title_tag) if title_tag else ""
		a_tag = li.find("a", class_="styles--1OnOt")
		job_url = a_tag["href"] if a_tag and a_tag.has_attr("href") else ""
		if job_url and not job_url.startswith("http"):
			job_url = job_url_base + job_url

		# Posted date
		posted_date = ""
		posted_tag = li.find("small", attrs={"data-ui": "job-posted"})
		if posted_tag:
			import re
			date_text = posted_tag.text.strip()
			match = re.search(r"Posted (\d+) days? ago", date_text, re.IGNORECASE)
			if match:
				days = int(match.group(1))
				posted_date_dt = now - timedelta(days=days)
				if posted_date_dt < days_ago:
					continue
				posted_date = posted_date_dt.strftime("%Y-%m-%d")
			elif "about 2 months ago" in date_text:
				posted_date_dt = now - timedelta(days=60)
				if posted_date_dt < days_ago:
					continue
				posted_date = posted_date_dt.strftime("%Y-%m-%d")
			else:
				posted_date = date_text
		else:
			continue

		# Department, type, workplace
		department = ""
		job_type = ""
		workplace = ""
		p_tag = li.find("p", class_="styles--2-8vn")
		if p_tag:
			spans = p_tag.find_all("span")
			for span in spans:
				if span.get("data-ui") == "job-workplace":
					workplace = clean_text(span)
				elif span.get("data-ui") == "job-department":
					department = clean_text(span)
				elif span.get("data-ui") == "job-type":
					job_type = clean_text(span)

		# Location
		location = ""
		loc_div = li.find("div", attrs={"data-ui": "job-location-tooltip"})
		if loc_div:
			location = clean_text(loc_div)

		jobs.append({
			"posted_date": posted_date,
			"company": "REDspace",
			"location": location,
			"job": title,
			"department": department,
			"type": job_type,
			"workplace": workplace,
			"url": job_url
		})
	print(jobs)
	return jobs