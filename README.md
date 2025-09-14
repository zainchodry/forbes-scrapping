# Forbes Web Scraper (Selenium + BeautifulSoup + Pandas)

This project is a Python-based web scraper that extracts articles related to **AI** from the Forbes website using **Selenium**, **BeautifulSoup**, and **Pandas**.  
It collects the following fields:

- Title  
- Description  
- Posted Date  
- Author Name  

The scraped data is exported into both **CSV** and **Excel** formats.

---

## 🚀 Features
- Scrapes multiple pages of Forbes search results  
- Uses Selenium to handle JavaScript-rendered content  
- BeautifulSoup for parsing the HTML DOM  
- Includes random delays to avoid bot detection  
- Exports results to `forbes.csv` and `forbes.xlsx`  

---

## 📦 Requirements
Make sure you have Python 3.8+ installed. Install dependencies:

```bash
pip install selenium beautifulsoup4 pandas openpyxl
