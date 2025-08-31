
from bs4 import BeautifulSoup
from datetime import timedelta

def clean_text(tag):
    if not tag:
        return ""
    text = tag.get_text(separator=" ", strip=True)
    return ' '.join(text.split())

def get_location(li):
    loc_dd = li.find("div", attrs={"data-automation-id": "locations"})
    if loc_dd:
        dd = loc_dd.find("dd")
        return clean_text(dd) if dd else ""
    return ""

def get_posted_date(li, now, days_ago):
    import re
    date_dd = li.find("div", attrs={"data-automation-id": "postedOn"})
    if date_dd:
        dd = date_dd.find("dd")
        if dd:
            date_text = clean_text(dd)
            if "Posted Today" in date_text:
                posted_date_dt = now
                return posted_date_dt.strftime("%Y-%m-%d")
            elif "Posted Yesterday" in date_text:
                posted_date_dt = now - timedelta(days=1)
                return posted_date_dt.strftime("%Y-%m-%d")
            match = re.search(r"Posted (\d+) Days Ago", date_text)
            if match:
                days = int(match.group(1))
                posted_date_dt = now - timedelta(days=days)
                if days > days_ago:
                    return None
                return posted_date_dt.strftime("%Y-%m-%d")
            elif "30+ Days Ago" in date_text:
                posted_date_dt = now - timedelta(days=31)
                if 31 > days_ago:
                    return None
                return posted_date_dt.strftime("%Y-%m-%d")
            else:
                return date_text
    return ""
