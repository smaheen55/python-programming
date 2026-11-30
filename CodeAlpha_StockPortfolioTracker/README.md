# Smart Stock Portfolio Tracker

## 1. Project Name
**Smart Stock Portfolio Tracker** (`CodeAlpha_StockPortfolioTracker`)

## 2. CodeAlpha Task Number
**Task 2 – Stock Portfolio Tracker** (CodeAlpha Python Programming Internship)

## 3. Project Description
Smart Stock Portfolio Tracker is a beginner-friendly, modular command-line Python application that helps users manage stock holdings, calculate individual and total investment values, view portfolio allocation analytics, and save timestamped portfolio snapshots to CSV files.

> **Important Note on Stock Prices:**  
> The stock prices used in this application (`AAPL: $180`, `TSLA: $250`, `GOOGL: $140`, `MSFT: $420`, `AMZN: $190`) are **hardcoded sample prices** stored in a Python dictionary for demonstration and educational purposes. They are **not live market prices**.

## 4. Objectives
- Allow users to add, search, update, remove, and view stock holdings via an interactive terminal menu.
- Compute individual and total investment values accurately using predefined stock prices.
- Validate user input thoroughly so invalid symbols, non-numeric entries, zero/negative quantities, or empty inputs never crash the program.
- Provide portfolio analytics (allocation percentages, total shares, highest-value holding) with safe empty-portfolio handling.
- Export current holdings and persistent timestamped snapshot history to CSV files using Python's `csv` module.

## 5. Features
- **Predefined Stock Database:** Displays available stocks (`AAPL`, `TSLA`, `GOOGL`, `MSFT`, `AMZN`) and their sample prices at startup.
- **Full Portfolio CRUD:** Add single or multiple stocks, search holdings, update share quantities, remove holdings, and view formatted tables.
- **Robust Input Validation:** Friendly error messages for invalid symbols, negative or zero quantities, decimals, non-numeric text, empty input, and nonexistent holdings.
- **Dedicated Analytics Module:** Displays total investment value, number of distinct stocks, total shares held, highest-value holding, and percentage breakdown per stock.
- **CSV Export & Snapshot History:** Saves current holdings to `data/portfolio.csv` and appends timestamped snapshots to `data/portfolio_history.csv` without overwriting previous history.

## 6. Technologies Used
- **Language:** Python 3
- **Standard Libraries:** `csv`, `os`, `datetime`, `unittest`, `tempfile` (for isolated tests)
- **External Dependencies:** None

## 7. Python Version Requirements
- **Python 3.8 or higher** (tested on **Python 3.12.2**).

## 8. Folder Structure
```text
CodeAlpha_StockPortfolioTracker/
│
├── main.py                  # Interactive CLI menu and program entry point
├── stock_data.py            # Hardcoded sample stock price dictionary & helpers
├── portfolio.py             # Portfolio CRUD operations, validation & calculations
├── analytics.py             # Portfolio analytics & percentage breakdown
├── file_manager.py          # CSV export and snapshot history management
├── data/
│   ├── portfolio.csv        # Latest saved portfolio holdings
│   └── portfolio_history.csv# Append-only timestamped portfolio snapshots
├── screenshots/
│   ├── portfolio_overview_analytics.png
│   └── portfolio_csv_history.png
├── tests/
│   └── test_stock_portfolio.py # Automated unittest suite (14 tests)
├── requirements.txt
├── .gitignore
└── README.md
```

## 9. Installation Instructions
1. Clone or download the repository:
   ```bash
   git clone https://github.com/<your-username>/CodeAlpha_StockPortfolioTracker.git
   cd CodeAlpha_StockPortfolioTracker
   ```
2. Verify Python 3 is installed (no `pip install` packages are needed since only standard libraries are used):
   ```bash
   python --version
   ```
   *(On Windows, if `python` points to the Microsoft Store alias, run using the full path to your installed `python.exe`.)*

## 10. Execution Commands
Run the application from the `CodeAlpha_StockPortfolioTracker` directory:
```bash
python main.py
```

Run the automated test suite:
```bash
python -m unittest discover -s tests -v
```

## 11. Example Input and Output
```text
================================================================
          SMART STOCK PORTFOLIO TRACKER
================================================================
Welcome! Manage your stock holdings, view portfolio analytics,
and save timestamped snapshots to CSV files.

Available Stocks:
------------------------------------------
Stock Symbol         Sample Price ($)
------------------------------------------
AAPL               $           180.00
TSLA               $           250.00
GOOGL              $           140.00
MSFT               $           420.00
AMZN               $           190.00
------------------------------------------
Note: Prices shown are predefined sample prices (not live market data).

Enter your choice (1-10): 2
Enter stock symbol (e.g., AAPL): AAPL
Enter quantity of shares: 5
[SUCCESS] Added 5 share(s) of AAPL to portfolio (Investment Value: $900.00).
Do you want to add another stock? (y/n): y
Enter stock symbol (e.g., AAPL): TSLA
Enter quantity of shares: 2
[SUCCESS] Added 2 share(s) of TSLA to portfolio (Investment Value: $500.00).
Do you want to add another stock? (y/n): n

Enter your choice (1-10): 6
Your Current Portfolio:
================================================================
Symbol          Price ($)     Quantity     Investment Value ($)
----------------------------------------------------------------
AAPL         $     180.00            5 $                 900.00
TSLA         $     250.00            2 $                 500.00
----------------------------------------------------------------
TOTAL PORTFOLIO INVESTMENT:              $              1,400.00
================================================================
```

### Screenshots
![Smart Stock Portfolio Tracker - Portfolio & Analytics](screenshots/portfolio_overview_analytics.png)

![Smart Stock Portfolio Tracker - CSV Export & Snapshot History](screenshots/portfolio_csv_history.png)

### How to Capture Additional Screenshots for Submission
1. Open your terminal (PowerShell, Command Prompt, or VS Code Terminal) inside `CodeAlpha_StockPortfolioTracker/`.
2. Run `python main.py` and perform sample actions (view stocks, add holdings, view analytics, save CSV).
3. Press `Win + Shift + S` on Windows (or use Snipping Tool) to capture clean screenshots of the menu, analytics summary, and CSV output.
4. Save screenshots in a `screenshots/` folder if you wish to embed them in your LinkedIn post or README.

## 12. Explanation of Main Functions
- `stock_data.py`:
  - `normalize_symbol(symbol)`: Standardizes stock symbols (`strip().upper()`).
  - `is_valid_stock(symbol)` & `get_stock_price(symbol)`: Checks availability and retrieves sample price.
  - `display_available_stocks()`: Prints the predefined stock price table.
- `portfolio.py`:
  - `validate_quantity(quantity_input)`: Rejects empty, non-numeric, decimal, zero, and negative inputs with helpful messages.
  - `add_stock()`, `search_stock()`, `update_stock_quantity()`, `remove_stock()`: Core dictionary-based portfolio operations.
  - `calculate_individual_investment()` & `calculate_total_investment()`: Computes `Stock Price * Quantity` and total portfolio value.
- `analytics.py`:
  - `calculate_investment_percentage()`: Computes `(Individual Investment / Total Investment) * 100` while guarding against division by zero.
  - `analyze_portfolio()` & `display_analytics()`: Computes total shares, distinct stock count, highest-value holding, and percentage allocations.
- `file_manager.py`:
  - `ensure_data_directory()`: Automatically creates `data/` if missing.
  - `save_portfolio_to_csv()`: Writes `data/portfolio.csv` and appends timestamped rows to `data/portfolio_history.csv`.
  - `load_portfolio_history()` & `display_portfolio_history()`: Reads and groups saved snapshots by timestamp.
- `main.py`:
  - `run_app()`: Runs the main 10-option menu loop until the user selects Exit (`10`).

## 13. Python Concepts Used
- **Dictionaries:** Storing hardcoded stock prices (`STOCK_PRICES`) and dynamic user holdings (`{symbol: quantity}`).
- **Functions & Modular Programming:** Separating concerns across `stock_data.py`, `portfolio.py`, `analytics.py`, `file_manager.py`, and `main.py`.
- **Loops & Conditionals:** Continuous `while True` menu loop and `if-elif-else` option routing.
- **Exception Handling & Input Validation:** Using `try-except` blocks (`ValueError`, `OSError`, `EOFError`, `KeyboardInterrupt`) and validation helpers.
- **File Handling & CSV Module:** Reading and writing structured CSV records with `csv.writer` and `csv.DictReader`.
- **Date & Time:** Recording snapshot timestamps with `datetime.now().strftime(...)`.
- **Unit Testing:** Writing automated tests with `unittest` and `tempfile.TemporaryDirectory()`.

## 14. Testing Information
The project includes 14 automated unit tests in `tests/test_stock_portfolio.py` covering:
- Adding holdings (`AAPL` x 5, `TSLA` x 2) and verifying total investment (`$1,400.00`).
- Searching existing and nonexistent stocks.
- Updating and removing existing and nonexistent holdings.
- Validation of invalid symbols, negative/zero quantities, decimals, non-numeric strings, and empty inputs.
- Safe handling of empty portfolios (display, analytics division-by-zero prevention, CSV save prevention).
- Automatic `data/` folder creation, `portfolio.csv` generation, and append-only `portfolio_history.csv` persistence across multiple saves.
- Analytics accuracy for total value, distinct stock count, total shares, highest-value holding, and allocation percentages.

## 15. Future Improvements
- Optional integration with a free public financial data API for live stock prices (with fallback to offline prices).
- Support for fractional shares or multi-currency portfolios.
- Exporting portfolio summary charts using `matplotlib` or terminal bar visualizations.
- Transaction log tracking buy/sell timestamps and average cost basis.
