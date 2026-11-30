"""
stock_data.py
-------------
Stores the predefined stock price dictionary and helper functions
for looking up and displaying available stocks.

Note: These stock prices are hardcoded sample values for demonstration
and learning purposes, not live market prices.
"""

# Hardcoded sample stock prices (in USD)
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190,
}


def normalize_symbol(symbol):
    """Clean and standardize a stock symbol (strip spaces and uppercase)."""
    if not isinstance(symbol, str):
        return ""
    return symbol.strip().upper()


def is_valid_stock(symbol, stock_prices=STOCK_PRICES):
    """Return True if the given stock symbol exists in the price dictionary."""
    clean_symbol = normalize_symbol(symbol)
    return clean_symbol in stock_prices


def get_stock_price(symbol, stock_prices=STOCK_PRICES):
    """Return the predefined price for a valid stock symbol, or None if invalid."""
    clean_symbol = normalize_symbol(symbol)
    return stock_prices.get(clean_symbol)


def get_available_stocks(stock_prices=STOCK_PRICES):
    """Return a copy of the available stock prices dictionary."""
    return dict(stock_prices)


def format_available_stocks(stock_prices=STOCK_PRICES):
    """Format the available stocks and sample prices as a readable table."""
    lines = [
        "-" * 42,
        f"{'Stock Symbol':<18} {'Sample Price ($)':>18}",
        "-" * 42,
    ]
    for symbol, price in stock_prices.items():
        lines.append(f"{symbol:<18} ${price:>17,.2f}")
    lines.append("-" * 42)
    lines.append("Note: Prices shown are predefined sample prices (not live market data).")
    return "\n".join(lines)


def display_available_stocks(stock_prices=STOCK_PRICES):
    """Print the available stocks table to the terminal."""
    print("\nAvailable Stocks:")
    print(format_available_stocks(stock_prices))
