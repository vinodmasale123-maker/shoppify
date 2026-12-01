import streamlit as st

# 1. Page Configuration
st.set_page_config(page_title="Ved Deals & Tech Picks", page_icon="🛍️", layout="wide")

# 2. Custom CSS for clean product cards
st.markdown("""
<style>
    .product-card {
        border: 1px solid #333;
        border-radius: 10px;
        padding: 15px;
        margin-bottom: 20px;
        background-color: #1e1e1e;
    }
    .stButton>button {
        width: 100%;
        border-radius: 6px;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# 3. Top Header & Mandatory Affiliate Disclosure
st.title("🛍️ shoppify")
st.info("ℹ️ **Affiliate Disclosure:** As an Amazon Associate and Flipkart Affiliate, I earn from qualifying purchases at no extra cost to you.")

# 4. Product Database (Replace the URLs with your actual SiteStripe / Flipkart Affiliate links)
PRODUCTS = [
    {
        "name": "Sony WH-1000XM5 Wireless Noise Cancelling Headphones",
        "category": "Audio & Tech",
        "image": "https://m.media-amazon.com/images/I/51aXvjzcukL._SL1500_.jpg",
        "highlights": "Industry-leading ANC, 30-hour battery life, crystal-clear hands-free calling.",
        "amazon_link": "https://www.amazon.in/dp/B09XS7JWHH?tag=YOUR_AMAZON_TAG-21",
        "flipkart_link": "https://www.flipkart.com/search?q=Sony+WH-1000XM5&affid=YOUR_FLIPKART_ID"
    },
    {
        "name": "Logitech MX Master 3S Wireless Performance Mouse",
        "category": "PC Accessories",
        "image": "https://m.media-amazon.com/images/I/61ni3t1ryQL._SL1500_.jpg",
        "highlights": "8K DPI optical sensor, quiet clicks, MagSpeed electromagnetic scrolling.",
        "amazon_link": "https://www.amazon.in/dp/B0B11LJ69K?tag=YOUR_AMAZON_TAG-21",
        "flipkart_link": "https://www.flipkart.com/search?q=Logitech+MX+Master+3S&affid=YOUR_FLIPKART_ID"
    },
    {
        "name": "Atomic Habits by James Clear (Paperback)",
        "category": "Books & Study",
        "image": "https://m.media-amazon.com/images/I/81F90H7hnML._SL1500_.jpg",
        "highlights": "Proven framework for building good habits and breaking bad ones.",
        "amazon_link": "https://www.amazon.in/dp/1847941834?tag=YOUR_AMAZON_TAG-21",
        "flipkart_link": "https://www.flipkart.com/search?q=Atomic+Habits&affid=YOUR_FLIPKART_ID"
    }
]

# 5. Sidebar Search & Category Filter
st.sidebar.header("Filter Products")
search_query = st.sidebar.text_input("🔍 Search products...", "")
categories = ["All"] + list(set(p["category"] for p in PRODUCTS))
selected_category = st.sidebar.selectbox("📂 Category", categories)

# Filter logic
filtered_products = [
    p for p in PRODUCTS
    if (selected_category == "All" or p["category"] == selected_category)
    and (search_query.lower() in p["name"].lower() or search_query.lower() in p["highlights"].lower())
]

# 6. Render Product Grid (3 Columns)
if not filtered_products:
    st.warning("No products matched your search.")
else:
    cols = st.columns(3)
    for index, product in enumerate(filtered_products):
        with cols[index % 3]:
            with st.container(border=True):
                st.image(product["image"], use_container_width=True)
                st.subheader(product["name"])
                st.caption(f"Category: {product['category']}")
                st.write(product["highlights"])
                
                # Action Buttons (Side-by-side)
                btn_col1, btn_col2 = st.columns(2)
                with btn_col1:
                    st.link_button("🟠 Buy on Amazon", product["amazon_link"], use_container_width=True)
                with btn_col2:
                    st.link_button("🔵 Buy on Flipkart", product["flipkart_link"], use_container_width=True)

# 7. Footer with Privacy Policy & Terms
st.divider()
with st.expander("📄 Privacy Policy & Affiliate Terms"):
    st.write("""
    **Privacy Policy:** This website uses third-party cookies from Amazon Associates and the Flipkart Affiliate Program 
    to track referrals when you click on product links. We do not collect or store your personal payment details; 
    all transactions happen securely on Amazon.in or Flipkart.com.
    """)
