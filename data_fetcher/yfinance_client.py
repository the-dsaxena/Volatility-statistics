import yfinance as yf

def get_stock_data(ticker_name, time_period):
    # getting stock using yfinance library
    stock = yf.Ticker(ticker_name)
    history_data = stock.history(period=time_period)
    
    # check if dataframe is empty
    if history_data.empty == True:
        print("Error: No data found for this stock") # print for debugging
        return None
        
    # we only need the close column for the math
    return history_data['Close']