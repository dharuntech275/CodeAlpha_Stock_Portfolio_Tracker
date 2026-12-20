stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 400,
    "AMZN": 190
}

portfolio = []

print("===== STOCK PORTFOLIO TRACKER =====")

print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(stock, ":", price)

while True:
    stock_name = input("\nEnter stock name (or DONE to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Invalid stock name!")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero!")
            continue

    except ValueError:
        print("Enter a valid number!")
        continue

    investment = stock_prices[stock_name] * quantity

    portfolio.append({
        "Stock": stock_name,
        "Quantity": quantity,
        "Price": stock_prices[stock_name],
        "Investment": investment
    })

    print("Stock added successfully!")

total_investment = 0

print("\n===== YOUR PORTFOLIO =====")

for item in portfolio:
    print("\nStock:", item["Stock"])
    print("Quantity:", item["Quantity"])
    print("Price:", item["Price"])
    print("Investment:", item["Investment"])

    total_investment += item["Investment"]

print("\nTotal Investment:", total_investment)

import csv

with open("portfolio_report.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["Stock", "Quantity", "Price", "Investment"]
    )
    writer.writeheader()
    writer.writerows(portfolio)

print("\nPortfolio saved successfully!")

