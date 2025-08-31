from companies.FiveHundredToOneThousand.empirelife import fetch_recent_EmpireLife_jobs
from companies.workday.terant import fetch_recent_teranet_jobs
from selenium.webdriver.chrome.webdriver import WebDriver as ChromeDriver
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



from companies.TwoHundredToFiveHundred.jsitelecom import fetch_recent_JSITelecom_jobs
from companies.workday.nasdaq import fetch_recent_nasdaq_jobs
from companies.TwoHundredToFiveHundred.safesoftware import fetch_recent_SafeSoftware_jobs

from companies.TwoHundredToFiveHundred.redspace import fetch_recent_REDspace_jobs
from companies.workday.rakutenkobo import fetch_recent_rakutenkobo_jobs


from companies.TwoHundredToFiveHundred.octasic import fetch_recent_Octasic_jobs
from companies.workday.orbis import fetch_recent_orbis_jobs
from companies.TwoHundredToFiveHundred.mayahtt import fetch_recent_MayaHTT_jobs

def main() -> None:
    driver: ChromeDriver = ChromeDriver()
    # fetch_recent_JSITelecom_jobs(driver)
    # fetch_recent_nasdaq_jobs(driver)
    # fetch_recent_SafeSoftware_jobs(driver)
    # fetch_recent_REDspace_jobs(driver)
    # fetch_recent_rakutenkobo_jobs(driver)
    # fetch_recent_Octasic_jobs(driver)
    # fetch_recent_orbis_jobs(driver)
    # fetch_recent_MayaHTT_jobs(driver)
    # fetch_recent_teranet_jobs(driver)
    # fetch_recent_EmpireLife_jobs(driver)
    driver.quit()

if __name__ == "__main__":
    main()
