from selenium.webdriver.remote.webdriver import WebDriver
from common.scrapeConstants import DAYS_COUNT_TO_SCRAPE
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
from datetime import datetime, timedelta
from companies.workday.main import clean_text, get_location, get_posted_date

url = "https://rakuten.wd1.myworkdayjobs.com/Kobo?locations=35e06daa02530156778b22150202f4d7&locations=b02ffbc17d0b019f32a364906f463033&jobFamily=c37e417fc77e01c2614f27b127003100&jobFamily=9a9ef1b18cc40188f0e2fddd27005b00"

def fetch_recent_rakutenkobo_jobs(driver: WebDriver) -> list:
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
		job_url = url  # All job links point to the main board URL
		company = "Rakuten Kobo"
		location = get_location(li)
		# Custom posted_date handling for Today/Yesterday
		import re
		date_dd = li.find("div", attrs={"data-automation-id": "postedOn"})
		posted_date = ""
		if date_dd:
			dd = date_dd.find("dd")
			if dd:
				date_text = clean_text(dd)
				if "Posted Today" in date_text:
					posted_date_dt = now
					posted_date = posted_date_dt.strftime("%Y-%m-%d")
				elif "Posted Yesterday" in date_text:
					posted_date_dt = now - timedelta(days=1)
					posted_date = posted_date_dt.strftime("%Y-%m-%d")
				else:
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