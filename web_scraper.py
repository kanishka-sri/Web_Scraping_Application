
import requests
from bs4 import BeautifulSoup
import csv

BASE_URL = "https://quotes.toscrape.com"


def scrape_quotes(all_pages=False):
    url = BASE_URL
    quotes_data = []

    try:
        while url:
            print(f"\nScraping: {url}")

            response = requests.get(url, timeout=15)
            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")
            quotes = soup.select(".quote")

            for quote in quotes:
                text = quote.select_one(".text")
                author = quote.select_one(".author")
                tags = quote.select(".tags .tag")

                quotes_data.append({
                    "Quote": text.get_text(strip=True) if text else "",
                    "Author": author.get_text(strip=True) if author else "",
                    "Tags": ", ".join(
                        tag.get_text(strip=True) for tag in tags
                    )
                })

            print(f"Collected {len(quotes_data)} quotes so far.")

            if not all_pages:
                break

            next_page = soup.select_one("li.next a")

            if next_page:
                url = BASE_URL + next_page["href"]
            else:
                url = None

        return quotes_data

    except requests.exceptions.RequestException as error:
        print("Website connection error:", error)
        return quotes_data


def save_to_csv(data):
    if not data:
        print("No data available to save.")
        return

    with open("quotes.csv", "w", newline="", encoding="utf-8") as file:
        fieldnames = ["Quote", "Author", "Tags"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)

    print("\nData successfully saved to quotes.csv!")


while True:
    print("\n===== INTERACTIVE WEB SCRAPER =====")
    print("1. Scrape First Page")
    print("2. Scrape All Pages")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        data = scrape_quotes()
        save_to_csv(data)

    elif choice == "2":
        data = scrape_quotes(all_pages=True)
        save_to_csv(data)

    elif choice == "3":
        print("Web Scraper closed. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")
