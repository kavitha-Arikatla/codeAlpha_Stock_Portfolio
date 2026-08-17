stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "AMZN": 170,
    "MSFT": 420
}

print("===== Stock Portfolio Tracker =====")

print("\nAvailable Stocks:")

for stock in stock_prices:
    print(stock, "-", stock_prices[stock])

stock = input("\nEnter stock name: ").upper()

quantity = int(input("Enter quantity: "))

if stock in stock_prices:

    price = stock_prices[stock]

    total = price * quantity

    print("\n----- Investment Details -----")
    print("Stock Name:", stock)
    print("Stock Price:", price)
    print("Quantity:", quantity)
    print("Total Investment:", total)

else:
    print("❌ Stock not available.")