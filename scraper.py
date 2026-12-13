import time
import requests
from bs4 import BeautifulSoup

# Paste your Web App URL here
WEBHOOK_URL = "https://script.google.com/macros/s/AKfycbzLd1kcj7lpeFvxDzTFOeRAMgBUg7a3Vrcd5istKP6i8nJVfsCP7xSYDDzrxTxjS28O/exec"

def populate_books():
    target_url = "http://books.toscrape.com/"
    response = requests.get(target_url)
    soup = BeautifulSoup(response.text, "html.parser")
    
    # Select all 20 book cards on the front page
    books = soup.select("article.product_pod")
    print(f"Found {len(books)} books. Sending to Google Sheets...")
    
    for index, book in enumerate(books, start=1):
        title = book.select_one("h3 a")["title"]
        price = book.select_one(".price_color").text
        relative_link = book.select_one("h3 a")["href"]
        full_link = f"http://books.toscrape.com/{relative_link}"
        
        payload = {
            "title": title,
            "price": price,
            "url": full_link
        }
        
        res = requests.post(WEBHOOK_URL, json=payload)
        print(f"[{index}/{len(books)}] Logged: {title} -> Status {res.status_code}")
        
        # Brief pause so Google Sheets appends rows cleanly in order
        time.sleep(0.5)

if __name__ == "__main__":
    populate_books()