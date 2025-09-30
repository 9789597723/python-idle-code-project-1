# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 2700,
    "MSFT": 320,
    "AMZN": 135
}

# Dictionary to hold user's stock portfolio
portfolio = {}

print("Welcome to the Stock Portfolio Tracker")
print("Enter stock symbol and quantity. Type 'done' to finish.\n")

# Input loop
while True:
    stock = input("Enter stock symbol (e.g., AAPL): ").upper()
    if stock == "DONE":
        break
    if stock not in stock_prices:
        print("Stock not found in price list. Please try again.")
        continue
    try:
        quantity = int(input(f"Enter quantity of {stock}: "))
        if quantity < 0:
            print("Quantity must be non-negative.")
            continue
    except ValueError:
        print("Invalid input. Please enter a number.")
        continue
    # Store in portfolio
    portfolio[stock] = portfolio.get(stock, 0) + quantity

# Calculate total investment
total_value = 0
print("\nYour Portfolio:")
for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    value = price * quantity
    total_value += value
    print(f"{stock}: {quantity} shares x ${price} = ${value}")

print(f"\nTotal Investment Value: ${total_value}")

# Option to save to file
save_option = input("\nDo you want to save the portfolio to a file? (yes/no): ").lower()
if save_option == "yes":
    filename = input("Enter filename (e.g., portfolio.txt or portfolio.csv): ")
    with open(filename, "w") as file:
        file.write("Stock,Quantity,Price,Value\n")
        for stock, quantity in portfolio.items():
            price = stock_prices[stock]
            value = price * quantity
            file.write(f"{stock},{quantity},{price},{value}\n")
        file.write(f"\nTotal Investment Value,,,{total_value}\n")
    print(f"Portfolio saved to {filename}")
