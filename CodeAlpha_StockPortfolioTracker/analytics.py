"""
analytics.py
------------
Dedicated portfolio analytics module.
Calculates total investment value, number of different stocks,
total shares held, highest-value stock holding, and each stock's
investment percentage while safely handling empty portfolios.
"""

from portfolio import calculate_total_investment, get_portfolio_holdings
from stock_data import STOCK_PRICES


def calculate_investment_percentage(individual_investment, total_investment):
    """
    Calculate Investment Percentage = (Individual Investment / Total Investment) * 100.
    Returns 0.0 if total_investment is zero or negative to avoid division by zero.
    """
    if total_investment <= 0:
        return 0.0
    return (individual_investment / total_investment) * 100


def analyze_portfolio(portfolio, stock_prices=STOCK_PRICES):
    """
    Compute summary analytics for the given portfolio dictionary.

    Returns:
        dict: Contains is_empty, total_investment, num_stocks, total_shares,
              highest_holding, and breakdown list.
    """
    if not portfolio:
        return {
            "is_empty": True,
            "total_investment": 0.0,
            "num_stocks": 0,
            "total_shares": 0,
            "highest_holding": None,
            "breakdown": [],
        }

    holdings = get_portfolio_holdings(portfolio, stock_prices)
    total_investment = calculate_total_investment(portfolio, stock_prices)
    total_shares = sum(item["quantity"] for item in holdings)

    breakdown = []
    for item in holdings:
        percentage = calculate_investment_percentage(item["investment"], total_investment)
        breakdown.append(
            {
                "symbol": item["symbol"],
                "price": item["price"],
                "quantity": item["quantity"],
                "investment": item["investment"],
                "percentage": percentage,
            }
        )

    # Sort breakdown from highest investment value to lowest for clear presentation
    breakdown.sort(key=lambda entry: entry["investment"], reverse=True)
    highest_holding = breakdown[0] if breakdown else None

    return {
        "is_empty": False,
        "total_investment": total_investment,
        "num_stocks": len(breakdown),
        "total_shares": total_shares,
        "highest_holding": highest_holding,
        "breakdown": breakdown,
    }


def format_analytics(portfolio, stock_prices=STOCK_PRICES):
    """Format portfolio analytics into a clean, readable terminal report."""
    report = analyze_portfolio(portfolio, stock_prices)

    if report["is_empty"]:
        return (
            "Portfolio Analytics:\n"
            "Your portfolio is currently empty. Add stocks to view analytics."
        )

    highest = report["highest_holding"]
    lines = [
        "=" * 64,
        "PORTFOLIO ANALYTICS SUMMARY",
        "=" * 64,
        f"Total Investment Value     : ${report['total_investment']:,.2f}",
        f"Number of Different Stocks : {report['num_stocks']}",
        f"Total Shares Held          : {report['total_shares']}",
        (
            f"Highest-Value Holding      : {highest['symbol']} "
            f"(${highest['investment']:,.2f}, {highest['percentage']:.2f}%)"
        ),
        "-" * 64,
        f"{'Stock':<10} {'Shares':>10} {'Investment ($)':>20} {'Allocation (%)':>20}",
        "-" * 64,
    ]

    for item in report["breakdown"]:
        lines.append(
            f"{item['symbol']:<10} "
            f"{item['quantity']:>10} "
            f"${item['investment']:>19,.2f} "
            f"{item['percentage']:>19.2f}%"
        )

    lines.append("=" * 64)
    return "\n".join(lines)


def display_analytics(portfolio, stock_prices=STOCK_PRICES):
    """Print the formatted portfolio analytics report."""
    print()
    print(format_analytics(portfolio, stock_prices))
