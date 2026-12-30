import requests
from bs4 import BeautifulSoup

# Love Holidays search for Egypt package holidays
url = "https://www.loveholidays.com/holidays/egypt.html"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "en-GB,en;q=0.9"
}

print("Fetching Egypt package holidays from Love Holidays...\n")

try:
    response = requests.get(url, headers=headers, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # Try to find holiday cards / titles
    holidays = soup.select("h2, h3, [class*='title'], [class*='name'], [class*='hotel']")

    print(f"Found {len(holidays)} possible results:\n")

    count = 0
    for item in holidays:
        text = item.get_text(strip=True)
        if text and len(text) > 10 and count < 15:  # filter short/empty text
            count += 1
            print(f"{count}. {text}")

    if count == 0:
        print("No clear results found. The page structure may have changed or is protected.")

except Exception as e:
    print("Error:", e)

print("\nDone.")
