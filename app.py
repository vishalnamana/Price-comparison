import streamlit as st
from amazon import get_amazon_price
from croma import get_croma_price
from utils import clean_price, compare_prices

st.title("🛒 Smart Price Comparison Tool")

product = st.text_input("Enter product name")

if st.button("Compare Prices"):
    if product:
        amazon_raw = get_amazon_price(product)
        croma_raw = get_croma_price(product)

        amazon_price = clean_price(amazon_raw)
        croma_price = clean_price(croma_raw)

        st.subheader("Results")

        st.write("Amazon:", amazon_raw if amazon_raw else "Not Available")
        st.write("Croma:", croma_raw if croma_raw else "Not Available")

        best = compare_prices(amazon_price, croma_price)

        st.success(f"👉 Best Option: {best}")
    else:
        st.warning("Please enter a product name")