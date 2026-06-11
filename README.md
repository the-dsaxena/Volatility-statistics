# Stock Risk Calculator 📈
**Author:** Dhruv Saxena  
**Subject:** 11th Grade Computer Science Project  

### What is this?
This is my attempt towards understanding the stocks volatility using statistical methods. It is a simple web application that helps users figure out how "risky" a stock is. You just type in a stock ticker (like AAPL or TSLA), pick a time period, and the app fetches historical data from the internet to calculate its annualized volatility. 

Based on the math, the app classifies the stock into three categories:
**Low Risk** (Conservative)
**Medium Risk** (Moderate)
**High Risk** (Aggressive)

### Technology Used
I built this project using Python and a few helpful libraries:
**Streamlit:** To create the web dashboard interface.
**yfinance:** To download the historical stock prices from Yahoo Finance.
**Numpy & Pandas:** To handle the math and calculate the standard deviation of daily returns.

### How to Run it on Your Computer
1. Download the code or clone this repository.
2. Open your terminal and install the required libraries by typing:
   `pip install -r requirements.txt`
3. Run the dashboard using Streamlit by typing:
   `streamlit run dashboard.py`