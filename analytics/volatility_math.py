import numpy as np

def calc_volatility(prices_list, days):
    # calculate percentage change from yesterday
    daily_ret = prices_list.pct_change()
    
    # remove NaN values so it doesn't crash
    daily_ret = daily_ret.dropna() 
    
    # get standard deviation using pandas
    std_dev = daily_ret.std()
    
    # multiply by square root of days (formula from internet)
    annual_vol = std_dev * np.sqrt(days)
    
    return annual_vol

def get_risk_level(vol):
    # simple if else condition to check risk
    if vol < 0.15:
        return "Low Risk"
    elif vol >= 0.15 and vol <= 0.30:
        return "Medium Risk"
    else:
        return "High Risk"