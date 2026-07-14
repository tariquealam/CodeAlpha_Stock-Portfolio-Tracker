import csv

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320,
    "AMZN": 150
}

portfolio = {}
total_investment = 0

print("=== Stock Portfolio Tracker ===")
print("Available Stocks:")

for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

num_stocks = int(input("\nHow many different stocks do you own? "))

for i in range(num_stocks):
    stock_name = input(f"\nEnter Stock {i+1} Name: ").upper()

    if stock_name not in stock_prices:
        print("Stock not available!")
        continue

    quantity = int(input("Enter Quantity: "))

    investment = stock_prices[stock_name] * quantity
    portfolio[stock_name] = {
        "Quantity": quantity,
        "Price": stock_prices[stock_name],
        "Investment": investment
    }

    total_investment += investment

print("\n===== Portfolio Summary =====")

for stock, details in portfolio.items():
    print(
        f"{stock} | Qty: {details['Quantity']} | "
        f"Price: ${details['Price']} | "
        f"Value: ${details['Investment']}"
    )

print(f"\nTotal Investment Value: ${total_investment}")

# Save to CSV
save = input("\nDo you want to save the report? (yes/no): ").lower()

if save == "yes":
    with open("portfolio_report.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["Stock", "Quantity", "Price", "Investment"])

        for stock, details in portfolio.items():
            writer.writerow([
                stock,
                details["Quantity"],
                details["Price"],
                details["Investment"]
            ])

        writer.writerow([])
        writer.writerow(["Total Investment", total_investment])

    print("Portfolio saved as portfolio_report.csv")

print("Thank you for using Stock Portfolio Tracker!")