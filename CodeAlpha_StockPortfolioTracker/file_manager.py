"""
file_manager.py
---------------
Handles saving the current portfolio and appending timestamped snapshots
to CSV files using Python's built-in csv module.
"""

import csv
import os
from datetime import datetime

from portfolio import calculate_total_investment, get_portfolio_holdings
from stock_data import STOCK_PRICES

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_DATA_DIR = os.path.join(BASE_DIR, "data")

PORTFOLIO_FILENAME = "portfolio.csv"
HISTORY_FILENAME = "portfolio_history.csv"

PORTFOLIO_HEADERS = [
    "Stock Symbol",
    "Stock Price",
    "Quantity",
    "Investment Value",
    "Total Investment",
]

HISTORY_HEADERS = [
    "Timestamp",
    "Stock Symbol",
    "Quantity",
    "Investment Value",
    "Portfolio Total",
]


def ensure_data_directory(data_dir=DEFAULT_DATA_DIR):
    """Create the data directory automatically if it does not exist."""
    os.makedirs(data_dir, exist_ok=True)
    return data_dir


def initialize_csv_files(data_dir=DEFAULT_DATA_DIR):
    """Ensure both CSV files exist with their expected headers if missing."""
    ensure_data_directory(data_dir)
    portfolio_path = os.path.join(data_dir, PORTFOLIO_FILENAME)
    history_path = os.path.join(data_dir, HISTORY_FILENAME)

    if not os.path.exists(portfolio_path) or os.path.getsize(portfolio_path) == 0:
        with open(portfolio_path, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(PORTFOLIO_HEADERS)

    if not os.path.exists(history_path) or os.path.getsize(history_path) == 0:
        with open(history_path, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(HISTORY_HEADERS)


def save_portfolio_to_csv(
    portfolio,
    stock_prices=STOCK_PRICES,
    data_dir=DEFAULT_DATA_DIR,
    timestamp=None,
):
    """
    Save the current portfolio to data/portfolio.csv and append a snapshot
    to data/portfolio_history.csv without overwriting previous history.

    Returns:
        tuple: (success: bool, message: str)
    """
    if not portfolio:
        return False, "Cannot save an empty portfolio. Please add at least one stock first."

    ensure_data_directory(data_dir)
    portfolio_path = os.path.join(data_dir, PORTFOLIO_FILENAME)
    history_path = os.path.join(data_dir, HISTORY_FILENAME)

    holdings = get_portfolio_holdings(portfolio, stock_prices)
    total_investment = calculate_total_investment(portfolio, stock_prices)
    snapshot_time = timestamp or datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        # 1. Overwrite current portfolio snapshot
        with open(portfolio_path, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(PORTFOLIO_HEADERS)
            for item in holdings:
                writer.writerow(
                    [
                        item["symbol"],
                        f"{item['price']:.2f}",
                        item["quantity"],
                        f"{item['investment']:.2f}",
                        f"{total_investment:.2f}",
                    ]
                )

        # 2. Append to history without destroying existing snapshots
        history_needs_header = (
            not os.path.exists(history_path) or os.path.getsize(history_path) == 0
        )
        with open(history_path, mode="a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            if history_needs_header:
                writer.writerow(HISTORY_HEADERS)
            for item in holdings:
                writer.writerow(
                    [
                        snapshot_time,
                        item["symbol"],
                        item["quantity"],
                        f"{item['investment']:.2f}",
                        f"{total_investment:.2f}",
                    ]
                )
    except OSError as exc:
        return False, f"Failed to save CSV files: {exc}"

    return (
        True,
        f"Portfolio saved to '{portfolio_path}' and snapshot recorded in '{history_path}' "
        f"at {snapshot_time}.",
    )


def load_portfolio_history(data_dir=DEFAULT_DATA_DIR):
    """Read and return all snapshot rows from portfolio_history.csv."""
    history_path = os.path.join(data_dir, HISTORY_FILENAME)
    if not os.path.exists(history_path):
        return []

    rows = []
    with open(history_path, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row.get("Timestamp") and row.get("Stock Symbol"):
                rows.append(row)
    return rows


def format_portfolio_history(data_dir=DEFAULT_DATA_DIR):
    """Format previously saved portfolio snapshots grouped by timestamp."""
    rows = load_portfolio_history(data_dir)
    if not rows:
        return "No saved portfolio history found yet. Save your portfolio (option 8) to create a snapshot."

    # Group rows by Timestamp while preserving chronological insertion order
    snapshots = {}
    for row in rows:
        ts = row["Timestamp"]
        snapshots.setdefault(ts, []).append(row)

    lines = [
        "=" * 64,
        "PORTFOLIO SNAPSHOT HISTORY",
        "=" * 64,
    ]

    for index, (ts, items) in enumerate(snapshots.items(), start=1):
        portfolio_total = float(items[0]["Portfolio Total"])
        lines.append(f"\nSnapshot #{index} | Date & Time: {ts}")
        lines.append("-" * 64)
        lines.append(f"{'Stock Symbol':<16} {'Quantity':>12} {'Investment Value ($)':>28}")
        lines.append("-" * 64)
        for item in items:
            inv_value = float(item["Investment Value"])
            lines.append(
                f"{item['Stock Symbol']:<16} {item['Quantity']:>12} ${inv_value:>27,.2f}"
            )
        lines.append("-" * 64)
        lines.append(f"{'Snapshot Portfolio Total:':<32} ${portfolio_total:>27,.2f}")

    lines.append("=" * 64)
    return "\n".join(lines)


def display_portfolio_history(data_dir=DEFAULT_DATA_DIR):
    """Print the formatted portfolio history to the terminal."""
    print()
    print(format_portfolio_history(data_dir))
