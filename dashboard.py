import streamlit as st
from config import settings
from data_fetcher.yfinance_client import get_stock_data
from analytics.volatility_math import calc_volatility, get_risk_level

# Project Author: Dhruv Saxena
# Computer Science Project - Stock Market Risk

st.title("Stock Risk Calculator 📈")
st.write("This app checks how risky a stock is using historical data.")

# getting user input
ticker = st.text_input("Enter Ticker (like AAPL or TSLA):", "TSLA")
ticker = ticker.upper() # make it uppercase just in case

# dropdown for time
period = st.selectbox("Choose time period:", ["6mo", "1y", "2y", "5y"])

if st.button("Click to Analyze"):
    st.write("Fetching data from internet...")
    
    try:
        # call my function to get data
        data = get_stock_data(ticker, period)
        
        if data is not None:
            # calculate the math part
            vol = calc_volatility(data, settings.TRADING_DAYS)
            risk = get_risk_level(vol)
            
            st.write("---")
            st.header(ticker + " Risk Results")
            
            # display the final math result
            st.write(f"**Volatility:** {vol * 100:.2f}%")
            
            # change color based on risk
            if risk == "High Risk":
                st.error("Classification: " + risk)
            elif risk == "Medium Risk":
                st.warning("Classification: " + risk)
            else:
                st.success("Classification: " + risk)
                
    except:
        # if something crashes
        st.write("Oops, something went wrong. Try a different stock name.")