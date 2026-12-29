price_today = {"RELIANCE.NS": 1218.30, "TCS.NS": 2454.50, "HDFCBANK.NS": 846.80, "INFY.NS": 1085.50, "ICICIBANK.NS": 1643.50}
price_month_ago = {"RELIANCE.NS": 1382.60, "TCS.NS": 2572.50, "HDFCBANK.NS": 857.25, "INFY.NS": 1151.30, "ICICIBANK.NS": 1593.40}
# two dictionaries
def pct_change(old, new) : 
    return (new-old)/old *100
# % change function defined and set to return a numerical value
best_ticker = 0  
best_change = 0
worst_ticker= 0
worst_change = 0
# variables made for best and worst performers
for ticker in price_today:
    change = pct_change(price_month_ago[ticker],price_today[ticker])
    # created function used to get the % change for each stock over the month
    print("Percentage Change for ", ticker, "is ",round(change,2), "%")

    if change >0 :
        print( "UP") 
    else :
        print ("DOWN")
        # changes in the month to be reported as per the fall or rise

    if change > best_change:
        best_change = change  
        best_ticker = ticker
    # setting the "best_change" variable to be same as "change" until the forementioned condition is violated, same for the corresponding ticker
    if change < worst_change:
        worst_change = change
        worst_ticker=ticker
    # setting the "worst_change" variable to be same as "change" until the forementioned condition is violated, same for the corresponding ticker
print("Best Performing Stock : ", best_ticker, round(best_change,2),"%")
print("Worst Performing Stock : ", worst_ticker, round(worst_change,2),"%")

