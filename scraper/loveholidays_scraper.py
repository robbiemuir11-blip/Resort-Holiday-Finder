import requests
from bs4 import BeautifulSoup

url = "https://en.wikipedia.org/wiki/Tourism_in_Egypt"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
}

print("Fetching information about Tourism in Egypt...\n")

try:
    response = requests.get(url, headers=headers, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # Get the main headings
    headings = soup.select("h2, h3")

    print("Main sections found:\n")

    count = 0
    for heading in headings:
        text = heading.get_text(strip=True)
        # Clean up the [edit] text Wikipedia adds
        text = text.replace("[edit]", "").strip()

        if text and len(text) > 3:
            count += 1
            print(f"{count}. {text}")
            if count >= 15:
                break

    print(f"\nSuccessfully scraped {count} sections!")

except Exception as e:
    print("Error:", e)

print("\nDone.")
