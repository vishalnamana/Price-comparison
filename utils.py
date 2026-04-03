def clean_price(price_text):
    try:
        price = price_text.replace("₹", "").replace(",", "").strip()
        return int(price)
    except:
        return None


def compare_prices(amazon_price, croma_price):
    if amazon_price is None:
        return "Croma"
    if croma_price is None:
        return "Amazon"

    if amazon_price < croma_price:
        return "Amazon"
    elif croma_price < amazon_price:
        return "Croma"
    else:
        return "Both same price"


def format_output(site, price):
    if price:
        return f"{site}: ₹{price}"
    else:
        return f"{site}: Not Available"