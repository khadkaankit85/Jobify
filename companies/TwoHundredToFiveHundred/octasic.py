
from selenium.webdriver.remote.webdriver import WebDriver
from datetime import datetime
from bs4 import BeautifulSoup

url = "https://career.octasic.com/jobs/English/"

def clean_text(tag):
	if not tag:
		return ""
	text = tag.get_text(separator=" ", strip=True)
	return ' '.join(text.split())

def fetch_recent_Octasic_jobs(driver: WebDriver) -> list:
	driver.get(url)
	html = driver.page_source
	soup = BeautifulSoup(html, "html.parser")
	jobs = []
	now = datetime.now()

	for div in soup.find_all("div", class_="cw-filter-joblist"):
		# Title and URL
		title_tag = div.find("a", class_="cw-3-title")
		title = clean_text(title_tag) if title_tag else ""
		job_url = title_tag["href"] if title_tag and title_tag.has_attr("href") else ""
		# Location (from filter-subhead)
		location = ""
		subhead = div.find("p", class_="filter-subhead")
		if subhead:
			location = clean_text(subhead.contents[0]) if subhead.contents else ""
		# Description
		desc_tag = div.find("p", class_="cw-bw")
		description = clean_text(desc_tag) if desc_tag else ""
		# Type and posted date
		type_ = ""
		posted_date = ""
		date_type_span = div.find("span", class_="search-date-type")
		if date_type_span:
			type_tag = date_type_span.find("span", class_="cw-full-time")
			type_ = clean_text(type_tag) if type_tag else ""
			date_tag = date_type_span.find("span", class_="search-date-opened")
			if date_tag:
				try:
					posted_date_dt = datetime.strptime(date_tag.text.strip(), "%m/%d/%Y")
					posted_date = posted_date_dt.strftime("%Y-%m-%d")
				except Exception:
					posted_date = date_tag.text.strip()
		jobs.append({
			"posted_date": posted_date,
			"company": "Octasic",
			"location": location,
			"job": title,
			"type": type_,
			"description": description,
			"url": job_url
		})
	print(jobs)
	return jobs