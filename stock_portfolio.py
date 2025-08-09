stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 320
}

portfolio_value = 0

print("Available stocks and prices:")
for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

while True:
    stock_name = input("Enter stock symbol (or 'done' to finish): ").upper()
    if stock_name.upper() == "DONE":
        break
    if stock_name.upper() not in stock_prices:
        print("Stock not found. Try again.")
        continue

    try:
        quantity = int(input(f"Enter quantity for {stock_name}: "))
        portfolio_value += stock_prices[stock_name] * quantity
    except ValueError:
        print("Invalid quantity. Please enter a number.")

print(f"\nTotal portfolio value: ${portfolio_value}")

save_option = input("Save result to file? (y/n): ").lower()
if save_option == "y":
    with open("portfolio.txt", "w") as file:
        file.write(f"Total portfolio value: ${portfolio_value}\n")
    print("Result saved to portfolio.txt")
