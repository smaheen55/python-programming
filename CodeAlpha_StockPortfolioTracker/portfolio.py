"""
portfolio.py
------------
Manages the user's stock portfolio using a Python dictionary.
Provides functions to add, search, update, remove, and display holdings,
along with input validation and investment value calculations.
"""

from stock_data import STOCK_PRICES, get_stock_price, is_valid_stock, normalize_symbol


def validate_quantity(quantity_input):
    """
    Validate that the provided quantity is a positive whole number.

    Returns:
        tuple: (is_valid: bool, parsed_quantity: int | None, error_message: str)
    """
    if isinstance(quantity_input, bool):
        return False, None, "Invalid quantity. Please enter a positive whole number."

    if isinstance(quantity_input, int):
        if quantity_input < 0:
            return False, None, "Quantity cannot be negative. Please enter a positive number."
        if quantity_input == 0:
            return False, None, "Quantity must be greater than zero."
        return True, quantity_input, ""

    if quantity_input is None:
        return False, None, "Quantity cannot be empty. Please enter a positive whole number."

    text = str(quantity_input).strip()
    if not text:
        return False, None, "Quantity cannot be empty. Please enter a positive whole number."

    # Check numeric conversion carefully so negative/zero/non-numeric inputs get clear messages
    try:
        numeric_value = float(text)
    except ValueError:
        return False, None, f"'{text}' is not a valid number. Please enter a positive whole number."

    if numeric_value < 0:
        return False, None, "Quantity cannot be negative. Please enter a positive number."
    if numeric_value == 0:
        return False, None, "Quantity must be greater than zero."
    if not numeric_value.is_integer():
        return False, None, "Please enter a whole number of shares (decimals are not supported)."

    return True, int(numeric_value), ""


def calculate_individual_investment(symbol, quantity, stock_prices=STOCK_PRICES):
    """Calculate Individual Investment = Stock Price * Quantity."""
    price = get_stock_price(symbol, stock_prices)
    if price is None:
        raise ValueError(f"Unknown stock symbol: {symbol}")
    return price * quantity


def calculate_total_investment(portfolio, stock_prices=STOCK_PRICES):
    """Calculate the total investment value across all stocks in the portfolio."""
    total = 0
    for symbol, quantity in portfolio.items():
        total += calculate_individual_investment(symbol, quantity, stock_prices)
    return total


def add_stock(portfolio, symbol, quantity_input, stock_prices=STOCK_PRICES):
    """
    Add a stock holding to the portfolio or increase its quantity if already present.

    Returns:
        tuple: (success: bool, message: str)
    """
    clean_symbol = normalize_symbol(symbol)
    if not clean_symbol:
        return False, "Stock symbol cannot be empty. Please enter a valid symbol."

    if not is_valid_stock(clean_symbol, stock_prices):
        available = ", ".join(stock_prices.keys())
        return False, f"Invalid stock symbol '{clean_symbol}'. Available stocks: {available}."

    is_valid, quantity, error_msg = validate_quantity(quantity_input)
    if not is_valid:
        return False, error_msg

    if clean_symbol in portfolio:
        previous_qty = portfolio[clean_symbol]
        portfolio[clean_symbol] = previous_qty + quantity
        new_value = calculate_individual_investment(
            clean_symbol, portfolio[clean_symbol], stock_prices
        )
        return (
            True,
            f"Added {quantity} more share(s) of {clean_symbol}. "
            f"Total shares: {portfolio[clean_symbol]} (Value: ${new_value:,.2f}).",
        )

    portfolio[clean_symbol] = quantity
    investment = calculate_individual_investment(clean_symbol, quantity, stock_prices)
    return (
        True,
        f"Added {quantity} share(s) of {clean_symbol} to portfolio "
        f"(Investment Value: ${investment:,.2f}).",
    )


def search_stock(portfolio, symbol, stock_prices=STOCK_PRICES):
    """
    Search for a stock in the user's portfolio.

    Returns:
        tuple: (found: bool, details: dict | None, message: str)
    """
    clean_symbol = normalize_symbol(symbol)
    if not clean_symbol:
        return False, None, "Stock symbol cannot be empty."

    if clean_symbol in portfolio:
        quantity = portfolio[clean_symbol]
        price = get_stock_price(clean_symbol, stock_prices)
        investment = calculate_individual_investment(clean_symbol, quantity, stock_prices)
        details = {
            "symbol": clean_symbol,
            "price": price,
            "quantity": quantity,
            "investment": investment,
        }
        message = (
            f"Found {clean_symbol} in your portfolio: "
            f"{quantity} share(s) at ${price:,.2f} each = ${investment:,.2f}."
        )
        return True, details, message

    if is_valid_stock(clean_symbol, stock_prices):
        price = get_stock_price(clean_symbol, stock_prices)
        return (
            False,
            None,
            f"{clean_symbol} is not in your portfolio yet (available sample price: ${price:,.2f}).",
        )

    return False, None, f"Stock '{clean_symbol}' was not found in your portfolio or available stocks."


def update_stock_quantity(portfolio, symbol, quantity_input, stock_prices=STOCK_PRICES):
    """
    Update the share quantity of an existing stock in the portfolio.

    Returns:
        tuple: (success: bool, message: str)
    """
    clean_symbol = normalize_symbol(symbol)
    if not clean_symbol:
        return False, "Stock symbol cannot be empty."

    if clean_symbol not in portfolio:
        return False, f"Cannot update '{clean_symbol}' because it is not in your portfolio."

    is_valid, new_quantity, error_msg = validate_quantity(quantity_input)
    if not is_valid:
        return False, error_msg

    old_quantity = portfolio[clean_symbol]
    portfolio[clean_symbol] = new_quantity
    new_investment = calculate_individual_investment(clean_symbol, new_quantity, stock_prices)
    return (
        True,
        f"Updated {clean_symbol} quantity from {old_quantity} to {new_quantity} share(s) "
        f"(New Value: ${new_investment:,.2f}).",
    )


def remove_stock(portfolio, symbol):
    """
    Remove a stock holding from the portfolio.

    Returns:
        tuple: (success: bool, message: str)
    """
    clean_symbol = normalize_symbol(symbol)
    if not clean_symbol:
        return False, "Stock symbol cannot be empty."

    if clean_symbol not in portfolio:
        return False, f"Cannot remove '{clean_symbol}' because it is not in your portfolio."

    removed_qty = portfolio.pop(clean_symbol)
    return True, f"Removed {clean_symbol} ({removed_qty} share(s)) from your portfolio."


def get_portfolio_holdings(portfolio, stock_prices=STOCK_PRICES):
    """Return a list of holding dictionaries with symbol, price, quantity, and investment."""
    holdings = []
    for symbol, quantity in portfolio.items():
        price = get_stock_price(symbol, stock_prices)
        investment = calculate_individual_investment(symbol, quantity, stock_prices)
        holdings.append(
            {
                "symbol": symbol,
                "price": price,
                "quantity": quantity,
                "investment": investment,
            }
        )
    return holdings


def format_portfolio(portfolio, stock_prices=STOCK_PRICES):
    """Format all portfolio holdings and the total investment value as a table."""
    if not portfolio:
        return "Your portfolio is currently empty. Add stocks using option 2 from the menu."

    holdings = get_portfolio_holdings(portfolio, stock_prices)
    total_investment = calculate_total_investment(portfolio, stock_prices)

    lines = [
        "=" * 64,
        f"{'Symbol':<12} {'Price ($)':>12} {'Quantity':>12} {'Investment Value ($)':>24}",
        "-" * 64,
    ]
    for item in holdings:
        lines.append(
            f"{item['symbol']:<12} "
            f"${item['price']:>11,.2f} "
            f"{item['quantity']:>12} "
            f"${item['investment']:>23,.2f}"
        )
    lines.append("-" * 64)
    lines.append(f"{'TOTAL PORTFOLIO INVESTMENT:':<40} ${total_investment:>22,.2f}")
    lines.append("=" * 64)
    return "\n".join(lines)


def display_portfolio(portfolio, stock_prices=STOCK_PRICES):
    """Print the formatted portfolio summary to the terminal."""
    print("\nYour Current Portfolio:")
    print(format_portfolio(portfolio, stock_prices))
