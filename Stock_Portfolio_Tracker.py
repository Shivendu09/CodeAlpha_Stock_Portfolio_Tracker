# -----------------------------------------
#   TASK 2 : STOCK PORTFOLIO TRACKER
#   CodeAlpha Internship – Python Task
# -----------------------------------------

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "META": 300,
    "AMZN": 155
}

portfolio = {}  # to store stock & quantity

print("📈 Welcome to the Stock Portfolio Tracker")
print("Available stocks and prices:")
for stock, price in stock_prices.items():
    print(f"{stock} : ${price}")

print("\nEnter your stock purchases.")
print("Type 'done' when finished.\n")

# Taking user input for stocks
while True:
    stock_name = input("Enter stock symbol (AAPL/TSLA/GOOGL/META/AMZN): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("❌ Invalid stock name! Try again.")
        continue

    try:
        qty = int(input("Enter quantity: "))
        if qty <= 0:
            print("❌ Quantity must be positive!")
            continue
        portfolio[stock_name] = portfolio.get(stock_name, 0) + qty
    except ValueError:
        print("❌ Please enter a valid number!")

# Calculating total investment
total_value = 0
print("\n--- Your Portfolio Summary ---")
for stock, qty in portfolio.items():
    price = stock_prices[stock]
    value = price * qty
    total_value += value
    print(f"{stock} - {qty} shares × ${price} = ${value}")

print(f"\n💰 Total Investment Value: ${total_value}")

# Optional: Save to file
save = input("\nDo you want to save the result to a file? (yes/no): ").lower()

if save == "yes":
    filename = "portfolio_report.txt"
    with open(filename, "w") as f:
        f.write("------ STOCK PORTFOLIO REPORT ------\n")
        for stock, qty in portfolio.items():
            price = stock_prices[stock]
            value = price * qty
            f.write(f"{stock} - {qty} × ${price} = ${value}\n")
        f.write(f"\nTotal Investment: ${total_value}\n")

    print(f"📄 Report saved successfully as {filename}")

print("\n✅ Task Completed Successfully!")
