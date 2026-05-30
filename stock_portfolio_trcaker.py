stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 320
}

total = 0

print("Stock Portfolio Tracker")

for stock in stocks:
    qty = int(input(f"Enter quantity for {stock}: "))
    total += stocks[stock] * qty

print("Total Investment Value =", total)

# Save result to file
file = open("portfolio.txt", "w")
file.write("Total Investment Value = " + str(total))
file.close()

print("Result saved in portfolio.txt")