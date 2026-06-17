# 📈 Stock Portfolio Tracker

A desktop-based **Stock Portfolio Tracker** built with **Python Tkinter** that allows users to manage stock investments, track portfolio performance, visualize allocations, and generate portfolio reports.

---

## 🚀 Features

### 📊 Portfolio Management

* Add stocks to your portfolio
* Remove individual stocks
* Clear the entire portfolio
* Automatic average purchase price calculation
* Real-time portfolio updates

### 💹 Stock Tracking

* Simulated live market prices
* Historical purchase prices
* Current portfolio valuation
* Profit/Loss calculation
* Profit/Loss percentage tracking
* Portfolio allocation percentage

### 📈 Statistics Dashboard

Displays:

* Total number of stocks
* Best-performing stock
* Worst-performing stock
* Overall portfolio return percentage
* Total invested amount
* Current portfolio value

### 📋 Detailed Stock Information

View detailed information for each stock:

* Stock symbol
* Quantity owned
* Average purchase price
* Current market price
* Total invested amount
* Current value
* Profit/Loss
* Profit/Loss percentage
* Last update timestamp

### 💾 Data Persistence

* Save portfolio to CSV
* Load portfolio from CSV
* Automatic portfolio restoration

### 📄 Export Reports

Generate professional TXT reports containing:

* Portfolio summary
* Investment statistics
* Individual stock performance
* Allocation breakdown

### 🥧 Portfolio Visualization

Interactive pie chart showing:

* Stock allocation percentages
* Portfolio distribution
* Total portfolio value

---

## 🛠 Technologies Used

* Python 3.x
* Tkinter
* CSV
* Matplotlib
* Datetime
* OS & Sys Modules

---

## 📂 Project Structure

```text
Stock-Portfolio-Tracker/
│
├── stock_portfolio_tracker.py
├── portfolio.csv
├── portfolio_report_YYYYMMDD_HHMMSS.txt
├── README.md
└── screenshots/
    ├── dashboard.png
    ├── pie_chart.png
    └── portfolio_table.png
```

---

## 📦 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/stock-portfolio-tracker.git
cd stock-portfolio-tracker
```

### 2. Install Dependencies

```bash
pip install matplotlib
```

Tkinter is included with most Python installations.

---

## ▶️ Running the Application

```bash
python stock_portfolio_tracker.py
```

---

## 📌 Available Stocks

The application currently includes the following predefined stocks:

| Symbol | Purchase Price | Market Price |
| ------ | -------------- | ------------ |
| AAPL   | ₹152.30        | ₹180.50      |
| TSLA   | ₹210.40        | ₹250.75      |
| GOOGL  | ₹118.75        | ₹140.25      |
| MSFT   | ₹310.50        | ₹378.90      |
| AMZN   | ₹142.60        | ₹175.30      |
| NVDA   | ₹280.90        | ₹460.15      |
| META   | ₹290.15        | ₹350.60      |
| NFLX   | ₹410.30        | ₹485.20      |
| ORCL   | ₹108.20        | ₹125.40      |
| AMD    | ₹89.45         | ₹115.80      |

---

## 📸 Screenshots

### Main Dashboard

Add your screenshot here:

```text
screenshots/dashboard.png
```

### Portfolio Table

Add your screenshot here:

```text
screenshots/portfolio_table.png
```

### Pie Chart Visualization

Add your screenshot here:

```text
screenshots/pie_chart.png
```

---

## 🔍 How It Works

1. Enter a stock symbol.
2. Enter the quantity purchased.
3. Click **Add Stock**.
4. The system automatically:

   * Retrieves purchase price
   * Retrieves current market price
   * Calculates investment value
   * Calculates profit/loss
5. View statistics and charts instantly.
6. Save or export reports whenever needed.

---

## 📊 Calculations

### Current Value

```python
Current Value = Quantity × Current Market Price
```

### Profit/Loss

```python
Profit/Loss = Current Value − Total Invested
```

### Profit/Loss Percentage

```python
Profit/Loss % = (Profit/Loss / Total Invested) × 100
```

### Allocation Percentage

```python
Allocation % = (Stock Value / Portfolio Value) × 100
```

---

## ⚠️ Note

This project uses **simulated stock prices** and is intended for:

* Learning purposes
* Portfolio tracking demonstrations
* Python GUI practice
* Data visualization projects

It is **not connected to real stock market APIs**.

---

## 🎯 Future Enhancements

* Real-time stock price API integration
* Dark mode UI
* Portfolio performance graphs
* Stock search and filtering
* SQLite database support
* User authentication
* Dividend tracking
* Multi-currency support

---

## 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a new branch

```bash
git checkout -b feature-name
```

3. Commit changes

```bash
git commit -m "Added new feature"
```

4. Push changes

```bash
git push origin feature-name
```

5. Create a Pull Request

---

## 📜 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author
 **pavish**
Developed using Python, Tkinter, and Matplotlib.

If you found this project useful, consider giving it a ⭐ on GitHub.
