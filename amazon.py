import requests
from bs4 import BeautifulSoup

def get_amazon_price(product):
    url = f"https://www.amazon.in/s?k={product.replace(' ', '+')}"
    
    headers = {
        "User-Agent": "Mozilla/5.0",
        "Accept-Language": "en-US,en;q=0.9"
    }

    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.content, "html.parser")

    # Try multiple selectors
    price = soup.select_one(".a-price-whole")

    if price:
        return price.text
    
    return None