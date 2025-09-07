# Task 2: Stock Portfolio Tracker for CodeAlpha Internship
# A simple tracker that calculates total investment using hardcoded stock prices.

# Hardcoded dictionary of stock prices (USD)
stock_prices = {
    "AAPL": 180,   # Apple
    "TSLA": 250,   # Tesla
    "GOOGL": 140,  # Alphabet
    "AMZN": 135    # Amazon
}

def calculate_investment():
    total_value = 0
    portfolio = {}

    print("Welcome to CodeAlpha Stock Portfolio Tracker 📈")
    print("Available stocks:", ", ".join(stock_prices.keys()))
    print("Type 'done' when finished.\n")

    while True:
        stock = input("Enter stock symbol: ").upper()
        if stock == "DONE":
            break
        elif stock not in stock_prices:
            print("❌ Stock not found. Try again.")
            continue

        try:
            quantity = int(input(f"Enter quantity of {stock}: "))
            value = stock_prices[stock] * quantity
            portfolio[stock] = portfolio.get(stock, 0) + value
            total_value += value
            print(f"Added {quantity} of {stock} worth ${value}")
        except ValueError:
            print("⚠ Please enter a valid number.")

    print("\n----- Portfolio Summary -----")
    for stock, value in portfolio.items():
        print(f"{stock}: ${value}")
    print("Total Investment Value:", total_value)

    # Optional: Save result in a file
    save = input("\nDo you want to save the portfolio to a file? (yes/no): ").lower()
    if save == "yes":
        with open("portfolio.txt", "w") as f:
            f.write("----- Portfolio Summary -----\n")
            for stock, value in portfolio.items():
                f.write(f"{stock}: ${value}\n")
            f.write(f"Total Investment Value: ${total_value}\n")
        print("✅ Portfolio saved to portfolio.txt")

# Run program
calculate_investment()