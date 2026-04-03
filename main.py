from amazon import get_amazon_price
from croma import get_croma_price
from utils import clean_price, compare_prices, format_output

product = input("Enter product name: ")

amazon_raw = get_amazon_price(product)
croma_raw = get_croma_price(product)

amazon_price = clean_price(amazon_raw)
croma_price = clean_price(croma_raw)

print(format_output("Amazon", amazon_price))
print(format_output("Croma", croma_price))

best = compare_prices(amazon_price, croma_price)
print(f"\n👉 Best option: {best}")