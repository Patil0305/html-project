import pandas as pd
import streamlit as st
from datetime import datetime
from streamlit_autorefresh import st_autorefresh
import yfinance as yf

# Auto refresh every 10 seconds
st_autorefresh(interval=10000, key="refresh")

# Get live prices from Yahoo Finance
btc = yf.Ticker("BTC-USD")
eth = yf.Ticker("ETH-USD")

btc_price = round(btc.history(period="1d")['Close'].iloc[-1], 2)
eth_price = round(eth.history(period="1d")['Close'].iloc[-1], 2)

# Current time
current_time = datetime.now()

# Create DataFrame
df = pd.DataFrame({
    'Currency': ['Bitcoin', 'Ethereum'],
    'Price (USD)': [btc_price, eth_price],
    'Time': [current_time.strftime("%Y-%m-%d %H:%M:%S")] * 2
})

# Dashboard
st.title("📈 Real-Time Crypto Dashboard")
# Currency Selection
option = st.selectbox(
    "Select Currency",
    ("Bitcoin", "Ethereum")
)

if option == "Bitcoin":
    st.metric("Bitcoin Price (USD)", btc_price)
else:
    st.metric("Ethereum Price (USD)", eth_price)
st.write("Live Cryptocurrency Prices")

# Table
st.dataframe(df)

# Chart
st.subheader("Price Chart")
chart_data = df.set_index('Currency')
st.bar_chart(chart_data['Price (USD)'])
# Line Chart
st.subheader("Price Trend")

btc_hist = btc.history(period="5d")
eth_hist = eth.history(period="5d")

line_data = pd.DataFrame({
    "Bitcoin": btc_hist["Close"].values,
    "Ethereum": eth_hist["Close"].values
})

st.line_chart(line_data)
st.subheader("Line Chart")

line_data = pd.DataFrame({
    'Bitcoin': [btc_price],
    'Ethereum': [eth_price]
})

st.line_chart(line_data)
# Download CSV Button
csv = df.to_csv(index=False)

st.download_button(
    label="📥 Download Data as CSV",
    data=csv,
    file_name="crypto_data.csv",
    mime="text/csv"
)

# Alert
st.subheader("Price Alert")

if btc_price > 65000:
    st.warning("⚠ Bitcoin price crossed 65000 USD")
else:
    st.success("✅ Bitcoin price is below 65000 USD")