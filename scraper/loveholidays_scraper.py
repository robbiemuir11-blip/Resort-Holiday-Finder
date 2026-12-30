import requests
from bs4 import BeautifulSoup
import time

url = "https://www.loveholidays.com/holidays/egypt.html"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8",
    "Accept-Language": "en-GB,en-US;q=0.9,en;q=0.8",
    "Accept-Encoding": "gzip, deflate, br",
    "Referer": "https://www.google.com/",
    "Connection": "keep-alive",
    "Upgrade-Insecure-Requests": "1",
    "Sec-Fetch-Dest": "document",
    "Sec-Fetch-Mode": "navigate",
    "Sec-Fetch-Site": "cross-site",
    "Sec-Fetch-User": "?1",
    "Cache-Control": "max-age=0"
}

print("Trying to fetch Egypt holidays from Love Holidays...\n")

try:
    session = requests.Session()
    response = session.get(url, headers=headers, timeout=20)

    print(f"Status code: {response.status_code}")

    if response.status_code == 403:
        print("\nStill blocked (403). Love Holidays is detecting the scraper.")
        print("This is very common with travel websites.")
    else:
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        # Try several common selectors
        titles = soup.select("h2, h3, [class*='title'], [class*='name'], [class*='hotel'], [class*='product']")

        print(f"Found {len(titles)} possible items:\n")

        count = 0
        for item in titles:
            text = item.get_text(strip=True)
            if text and 15 < len(text) < 120:
                count += 1
                print(f"{count}. {text}")
                if count >= 12:
                    break

        if count == 0:
            print("No useful results found. The page is probably protected or structured differently.")

except Exception as e:
    print("Error:", e)

print("\nFinished.")
