"""
main.py
-------
Command-line entry point for the Smart Stock Portfolio Tracker
(CodeAlpha Python Programming Internship - Task 2).
"""

from analytics import display_analytics
from file_manager import (
    DEFAULT_DATA_DIR,
    display_portfolio_history,
    initialize_csv_files,
    save_portfolio_to_csv,
)
from portfolio import (
    add_stock,
    display_portfolio,
    remove_stock,
    search_stock,
    update_stock_quantity,
)
from stock_data import STOCK_PRICES, display_available_stocks


def print_banner():
    """Display the application title and welcome message."""
    print("=" * 64)
    print("          SMART STOCK PORTFOLIO TRACKER")
    print("=" * 64)
    print("Welcome! Manage your stock holdings, view portfolio analytics,")
    print("and save timestamped snapshots to CSV files.")


def print_menu():
    """Display the numbered main menu options."""
    print("\n" + "-" * 42)
    print("MAIN MENU")
    print("-" * 42)
    print("1. View Available Stocks")
    print("2. Add Stock")
    print("3. Search Stock")
    print("4. Update Stock Quantity")
    print("5. Remove Stock")
    print("6. View Portfolio")
    print("7. View Portfolio Analytics")
    print("8. Save Portfolio to CSV")
    print("9. View Portfolio History")
    print("10. Exit")
    print("-" * 42)


def handle_add_stock(portfolio):
    """Prompt the user to add one or multiple stocks to the portfolio."""
    while True:
        symbol = input("\nEnter stock symbol (e.g., AAPL): ")
        quantity = input("Enter quantity of shares: ")
        success, message = add_stock(portfolio, symbol, quantity, STOCK_PRICES)
        if success:
            print(f"[SUCCESS] {message}")
        else:
            print(f"[ERROR] {message}")

        again = input("Do you want to add another stock? (y/n): ").strip().lower()
        if again not in ("y", "yes"):
            break


def handle_search_stock(portfolio):
    """Prompt the user for a stock symbol and display search results."""
    symbol = input("\nEnter stock symbol to search: ")
    found, _, message = search_stock(portfolio, symbol, STOCK_PRICES)
    prefix = "[FOUND]" if found else "[INFO]"
    print(f"{prefix} {message}")


def handle_update_stock(portfolio):
    """Prompt the user to update the quantity of an existing stock."""
    if not portfolio:
        print("\n[INFO] Your portfolio is empty. Add a stock first.")
        return

    symbol = input("\nEnter stock symbol to update: ")
    quantity = input("Enter new share quantity: ")
    success, message = update_stock_quantity(portfolio, symbol, quantity, STOCK_PRICES)
    prefix = "[SUCCESS]" if success else "[ERROR]"
    print(f"{prefix} {message}")


def handle_remove_stock(portfolio):
    """Prompt the user to remove a stock from the portfolio."""
    if not portfolio:
        print("\n[INFO] Your portfolio is empty. Nothing to remove.")
        return

    symbol = input("\nEnter stock symbol to remove: ")
    success, message = remove_stock(portfolio, symbol)
    prefix = "[SUCCESS]" if success else "[ERROR]"
    print(f"{prefix} {message}")


def handle_save_portfolio(portfolio):
    """Save the current portfolio and append a snapshot to CSV."""
    success, message = save_portfolio_to_csv(portfolio, STOCK_PRICES, DEFAULT_DATA_DIR)
    prefix = "[SUCCESS]" if success else "[ERROR]"
    print(f"\n{prefix} {message}")


def run_app():
    """Run the main interactive CLI loop until the user chooses Exit."""
    portfolio = {}
    initialize_csv_files(DEFAULT_DATA_DIR)

    print_banner()
    display_available_stocks(STOCK_PRICES)

    while True:
        print_menu()
        try:
            choice = input("Enter your choice (1-10): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\nExiting Smart Stock Portfolio Tracker. Goodbye!")
            break

        if not choice:
            print("\n[ERROR] Input cannot be empty. Please choose an option between 1 and 10.")
            continue

        try:
            if choice == "1":
                display_available_stocks(STOCK_PRICES)
            elif choice == "2":
                handle_add_stock(portfolio)
            elif choice == "3":
                handle_search_stock(portfolio)
            elif choice == "4":
                handle_update_stock(portfolio)
            elif choice == "5":
                handle_remove_stock(portfolio)
            elif choice == "6":
                display_portfolio(portfolio, STOCK_PRICES)
            elif choice == "7":
                display_analytics(portfolio, STOCK_PRICES)
            elif choice == "8":
                handle_save_portfolio(portfolio)
            elif choice == "9":
                display_portfolio_history(DEFAULT_DATA_DIR)
            elif choice == "10":
                print("\nThank you for using Smart Stock Portfolio Tracker. Goodbye!")
                break
            else:
                print("\n[ERROR] Invalid choice. Please enter a number from 1 to 10.")
        except (EOFError, KeyboardInterrupt):
            print("\n\nExiting Smart Stock Portfolio Tracker. Goodbye!")
            break


if __name__ == "__main__":
    run_app()
