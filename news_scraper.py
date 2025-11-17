import requests
from bs4 import BeautifulSoup
URL = "https://news.ycombinator.com/"
response = requests.get(URL)
soup = BeautifulSoup(response.text, "html.parser")
headlines = soup.find_all("a", class_="storylink")  
with open("headlines.txt", "w", encoding="utf-8") as f:
    for h in headlines:
        f.write(h.get_text(strip=True) + "\n")
print("Scraping completed! Check headlines.txt")
