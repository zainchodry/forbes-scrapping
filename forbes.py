import time
import random
import pandas as pd
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

options = Options()
options.add_argument("--headless")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument(
    "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)

driver = webdriver.Chrome(options=options)

data = {
    "title": [],
    "description": [],
    "posted_date": [],
    "author_name": [],
}

try:
    for page in range(1, 6):
        url = f"https://www.forbes.com/search/?q=AI&page={page}"
        print(f"Opening Forbes page {page}")
        driver.get(url)

        time.sleep(random.uniform(3, 6))

        soup = BeautifulSoup(driver.page_source, "html.parser")

        elements = soup.select("div.CardArticle_wrapper__MpbGX")

        for element in elements:
            title_tag = element.select_one("h3.CardArticle_headline___NhjF")
            desc_tag = element.select_one("p.CardArticle_description__2fQbs")
            date_tag = element.select_one("span.ycHdAQ4U.CardArticle_date__1JhuI")
            author_tag = element.select_one("div.Na3NTglQ _51GWpoAk.CardArticle_byline__jgTEr")

            title = title_tag.get_text(strip=True) if title_tag else "N/A"
            description = desc_tag.get_text(strip=True) if desc_tag else "N/A"
            posted_date = date_tag.get_text(strip=True) if date_tag else "N/A"
            author_name = author_tag.get_text(strip=True) if author_tag else "N/A"

            data["title"].append(title)
            data["description"].append(description)
            data["posted_date"].append(posted_date)
            data["author_name"].append(author_name)

            print(f"Title: {title}")
            print(f"Description: {description}")
            print(f"Posted Date: {posted_date}")
            print(f"Author: {author_name}")
            print("—" * 40)

    # Save results
    df = pd.DataFrame(data)
    df.to_csv("forbes.csv", index=False)
    df.to_excel("forbes.xlsx", index=False)

except Exception as e:
    print(f"An Exception Occurred: {e}")

finally:
    driver.quit()
    print("Scraping Completed Successfully ✅")
