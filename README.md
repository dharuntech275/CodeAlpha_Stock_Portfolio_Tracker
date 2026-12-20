# Stock Portfolio Tracker Using Python

## Project Overview
The Stock Portfolio Tracker is a simple Python-based application developed as part of the CodeAlpha Python Programming Internship.

This application allows users to enter stock names and quantities and calculates the total investment value using predefined stock prices.

## Project Objectives
- To calculate stock investment values.
- To manage multiple stock entries.
- To display the total portfolio investment.
- To save portfolio details in a CSV file.

## Features
- Displays available stock names and prices.
- Accepts stock names and quantities from users.
- Validates stock names and quantities.
- Calculates individual stock investment values.
- Calculates the total investment amount.
- Exports portfolio details to a CSV file.

## Technologies Used
- Python
- Dictionary
- Lists
- While Loop
- Conditional Statements
- Functions and Basic Input/Output
- CSV File Handling

## Available Stocks

| Stock Symbol | Price |
|---|---:|
| AAPL | 180 |
| TSLA | 250 |
| GOOGL | 140 |
| MSFT | 400 |
| AMZN | 190 |

*Note: These are predefined sample prices, not live market prices.*

## How to Run the Project

1. Install Python on your computer.
2. Clone or download this repository.
3. Open the project folder in VS Code.
4. Open the terminal.
5. Run the following command:

```bash
python stock_portfolio.py
```

6. Enter the stock symbol and quantity.
7. Type DONE to finish adding stocks.
8. View the total investment value.

## Sample Output

```text
===== STOCK PORTFOLIO TRACKER =====

Available Stocks:
AAPL : 180
TSLA : 250
GOOGL : 140
MSFT : 400
AMZN : 190

Enter stock name: AMZN
Enter quantity: 200

Stock added successfully!

===== YOUR PORTFOLIO =====

Stock: AMZN
Quantity: 200
Price: 190
Investment: 38000

Total Investment: 38000

Portfolio saved successfully!
```

## Output File
The application generates a CSV file named:

`portfolio_report.csv`

It contains:
- Stock Name
- Quantity
- Price
- Investment Value

## Internship Details

**Internship Provider:** CodeAlpha

**Domain:** Python Programming

**Task:** Task 2 - Stock Portfolio Tracker

## Author
**Dharun M.**

---

This project was developed to improve my Python programming skills and gain practical experience in building real-world applications.

