import streamlit as st
from utils import StockAPI

# Intiliaze a black web app
st.set_page_config(page_title = "Stock Market Project", layout="wide")

# Load the stop api and stored in cache
@st.cache_resource
def get_stock_client():
    return StockAPI()

client = StockAPI()

@st.cache_data(ttl=3600)
def get_company_symbols(company: str):
    return client.get_symbols(company)


@st.cache_data(ttl=3600)
def get_stock_data(symbol: str):
    return client.get_daily_prices(symbol)

# show the title for web app
st.title("This my stock market project")
st.subheader("by Prathamesh Jadhav")

# Take company name as input from user
company = st.text_input("Enter the company name : ")

if company:
    search_df = client.get_symbols(company)
    symbols = search_df["1. symbol"].tolist()
    # dropdown of symbols
    sel_symbol = st.selectbox("Select the symbol", options=symbols)
    sel_df = search_df[search_df["1. symbol"] == sel_symbol]
    st.dataframe(sel_df)
    # Add the button
    button = st.button("Plot Chart", type = "primary")
    # if the button is pressed then load the datframe from the api
    if button:
        stock_df = client.get_daily_prices(sel_symbol)
        st.dataframe(stock_df.head())
        fig = client.plot_candlestick(stock_df)
        st.plotly_chart(fig)