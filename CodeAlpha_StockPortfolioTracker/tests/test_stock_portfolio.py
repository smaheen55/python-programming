"""
test_stock_portfolio.py
-----------------------
Automated unit tests for Smart Stock Portfolio Tracker using Python's unittest module.
Uses temporary directories so actual user CSV data is never modified.
"""

import csv
import os
import sys
import tempfile
import unittest

# Ensure project root is on sys.path so modules import cleanly
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from analytics import analyze_portfolio, calculate_investment_percentage, format_analytics
from file_manager import (
    HISTORY_HEADERS,
    PORTFOLIO_HEADERS,
    format_portfolio_history,
    load_portfolio_history,
    save_portfolio_to_csv,
)
from portfolio import (
    add_stock,
    calculate_total_investment,
    format_portfolio,
    remove_stock,
    search_stock,
    update_stock_quantity,
)
from stock_data import STOCK_PRICES


class TestStockPortfolioTracker(unittest.TestCase):
    """Test suite covering core portfolio operations, validation, analytics, and CSV export."""

    def setUp(self):
        self.portfolio = {}

    def test_01_add_aapl_quantity_5(self):
        success, msg = add_stock(self.portfolio, "AAPL", "5", STOCK_PRICES)
        self.assertTrue(success)
        self.assertEqual(self.portfolio["AAPL"], 5)
        self.assertIn("AAPL", msg)

    def test_02_add_tsla_quantity_2(self):
        success, msg = add_stock(self.portfolio, "tsla", "2", STOCK_PRICES)
        self.assertTrue(success)
        self.assertEqual(self.portfolio["TSLA"], 2)
        self.assertIn("TSLA", msg)

    def test_03_verify_total_investment_1400(self):
        add_stock(self.portfolio, "AAPL", 5, STOCK_PRICES)
        add_stock(self.portfolio, "TSLA", 2, STOCK_PRICES)
        total = calculate_total_investment(self.portfolio, STOCK_PRICES)
        self.assertEqual(total, 1400)

    def test_04_search_existing_stock(self):
        add_stock(self.portfolio, "AAPL", 5, STOCK_PRICES)
        found, details, msg = search_stock(self.portfolio, "aapl", STOCK_PRICES)
        self.assertTrue(found)
        self.assertIsNotNone(details)
        self.assertEqual(details["symbol"], "AAPL")
        self.assertEqual(details["quantity"], 5)
        self.assertEqual(details["investment"], 900)
        self.assertIn("AAPL", msg)

    def test_05_search_nonexistent_stock(self):
        add_stock(self.portfolio, "AAPL", 5, STOCK_PRICES)
        found, details, msg = search_stock(self.portfolio, "NFLX", STOCK_PRICES)
        self.assertFalse(found)
        self.assertIsNone(details)
        self.assertIn("not found", msg.lower())

        # Also test valid stock not yet in portfolio
        found_tsla, details_tsla, msg_tsla = search_stock(self.portfolio, "TSLA", STOCK_PRICES)
        self.assertFalse(found_tsla)
        self.assertIsNone(details_tsla)
        self.assertIn("not in your portfolio", msg_tsla.lower())

    def test_06_update_existing_and_nonexistent_holding(self):
        add_stock(self.portfolio, "AAPL", 5, STOCK_PRICES)
        success, msg = update_stock_quantity(self.portfolio, "AAPL", "10", STOCK_PRICES)
        self.assertTrue(success)
        self.assertEqual(self.portfolio["AAPL"], 10)
        self.assertIn("10", msg)

        # Updating nonexistent stock should fail gracefully
        fail_ok, fail_msg = update_stock_quantity(self.portfolio, "MSFT", "3", STOCK_PRICES)
        self.assertFalse(fail_ok)
        self.assertIn("not in your portfolio", fail_msg.lower())

    def test_07_remove_existing_and_nonexistent_holding(self):
        add_stock(self.portfolio, "AAPL", 5, STOCK_PRICES)
        success, msg = remove_stock(self.portfolio, "AAPL")
        self.assertTrue(success)
        self.assertNotIn("AAPL", self.portfolio)
        self.assertIn("Removed AAPL", msg)

        fail_ok, fail_msg = remove_stock(self.portfolio, "AAPL")
        self.assertFalse(fail_ok)
        self.assertIn("not in your portfolio", fail_msg.lower())

    def test_08_add_invalid_stock(self):
        success, msg = add_stock(self.portfolio, "INVALID", "5", STOCK_PRICES)
        self.assertFalse(success)
        self.assertEqual(self.portfolio, {})
        self.assertIn("invalid stock symbol", msg.lower())

        empty_ok, empty_msg = add_stock(self.portfolio, "   ", "5", STOCK_PRICES)
        self.assertFalse(empty_ok)
        self.assertIn("empty", empty_msg.lower())

    def test_09_negative_and_zero_quantity(self):
        neg_ok, neg_msg = add_stock(self.portfolio, "AAPL", "-3", STOCK_PRICES)
        self.assertFalse(neg_ok)
        self.assertIn("negative", neg_msg.lower())

        zero_ok, zero_msg = add_stock(self.portfolio, "AAPL", "0", STOCK_PRICES)
        self.assertFalse(zero_ok)
        self.assertIn("greater than zero", zero_msg.lower())
        self.assertEqual(self.portfolio, {})

    def test_10_non_numeric_and_empty_quantity(self):
        bad_ok, bad_msg = add_stock(self.portfolio, "AAPL", "abc", STOCK_PRICES)
        self.assertFalse(bad_ok)
        self.assertIn("not a valid number", bad_msg.lower())

        empty_ok, empty_msg = add_stock(self.portfolio, "AAPL", "   ", STOCK_PRICES)
        self.assertFalse(empty_ok)
        self.assertIn("empty", empty_msg.lower())

        float_ok, float_msg = add_stock(self.portfolio, "AAPL", "2.5", STOCK_PRICES)
        self.assertFalse(float_ok)
        self.assertIn("whole number", float_msg.lower())

    def test_11_empty_portfolio_handling(self):
        self.assertEqual(calculate_total_investment(self.portfolio, STOCK_PRICES), 0)
        self.assertIn("empty", format_portfolio(self.portfolio, STOCK_PRICES).lower())

        report = analyze_portfolio(self.portfolio, STOCK_PRICES)
        self.assertTrue(report["is_empty"])
        self.assertEqual(report["total_investment"], 0.0)
        self.assertEqual(report["num_stocks"], 0)
        self.assertEqual(report["total_shares"], 0)
        self.assertIsNone(report["highest_holding"])
        self.assertEqual(calculate_investment_percentage(100, 0), 0.0)
        self.assertIn("empty", format_analytics(self.portfolio, STOCK_PRICES).lower())

        with tempfile.TemporaryDirectory() as tmpdir:
            ok, msg = save_portfolio_to_csv(self.portfolio, STOCK_PRICES, data_dir=tmpdir)
            self.assertFalse(ok)
            self.assertIn("empty", msg.lower())

    def test_12_save_portfolio_to_csv_creates_dir_and_files(self):
        add_stock(self.portfolio, "AAPL", 5, STOCK_PRICES)
        add_stock(self.portfolio, "TSLA", 2, STOCK_PRICES)

        with tempfile.TemporaryDirectory() as tmpdir:
            nested_data_dir = os.path.join(tmpdir, "nested_data")
            ok, msg = save_portfolio_to_csv(
                self.portfolio,
                STOCK_PRICES,
                data_dir=nested_data_dir,
                timestamp="2026-11-30 16:45:00",
            )
            self.assertTrue(ok)
            self.assertIn("2026-11-30 16:45:00", msg)

            portfolio_csv = os.path.join(nested_data_dir, "portfolio.csv")
            history_csv = os.path.join(nested_data_dir, "portfolio_history.csv")
            self.assertTrue(os.path.exists(portfolio_csv))
            self.assertTrue(os.path.exists(history_csv))

            with open(portfolio_csv, mode="r", newline="", encoding="utf-8") as f:
                rows = list(csv.reader(f))
            self.assertEqual(rows[0], PORTFOLIO_HEADERS)
            self.assertEqual(len(rows), 3)
            self.assertEqual(rows[1], ["AAPL", "180.00", "5", "900.00", "1400.00"])
            self.assertEqual(rows[2], ["TSLA", "250.00", "2", "500.00", "1400.00"])

    def test_13_history_persists_across_multiple_saves(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            add_stock(self.portfolio, "AAPL", 5, STOCK_PRICES)
            ok1, _ = save_portfolio_to_csv(
                self.portfolio,
                STOCK_PRICES,
                data_dir=tmpdir,
                timestamp="2026-11-30 10:00:00",
            )
            self.assertTrue(ok1)

            add_stock(self.portfolio, "TSLA", 2, STOCK_PRICES)
            ok2, _ = save_portfolio_to_csv(
                self.portfolio,
                STOCK_PRICES,
                data_dir=tmpdir,
                timestamp="2026-11-30 11:00:00",
            )
            self.assertTrue(ok2)

            history_rows = load_portfolio_history(data_dir=tmpdir)
            self.assertEqual(len(history_rows), 3)
            self.assertEqual(list(history_rows[0].keys()), HISTORY_HEADERS)
            self.assertEqual(history_rows[0]["Timestamp"], "2026-11-30 10:00:00")
            self.assertEqual(history_rows[0]["Portfolio Total"], "900.00")
            self.assertEqual(history_rows[1]["Timestamp"], "2026-11-30 11:00:00")
            self.assertEqual(history_rows[2]["Portfolio Total"], "1400.00")

            formatted_history = format_portfolio_history(data_dir=tmpdir)
            self.assertIn("Snapshot #1", formatted_history)
            self.assertIn("Snapshot #2", formatted_history)

    def test_14_portfolio_analytics_calculations(self):
        add_stock(self.portfolio, "AAPL", 5, STOCK_PRICES)   # 900
        add_stock(self.portfolio, "TSLA", 2, STOCK_PRICES)   # 500
        add_stock(self.portfolio, "GOOGL", 1, STOCK_PRICES)  # 140
        # Total = 1540, total shares = 8, num_stocks = 3

        report = analyze_portfolio(self.portfolio, STOCK_PRICES)
        self.assertFalse(report["is_empty"])
        self.assertEqual(report["total_investment"], 1540)
        self.assertEqual(report["num_stocks"], 3)
        self.assertEqual(report["total_shares"], 8)
        self.assertEqual(report["highest_holding"]["symbol"], "AAPL")
        self.assertEqual(report["highest_holding"]["investment"], 900)

        percentages = {item["symbol"]: item["percentage"] for item in report["breakdown"]}
        self.assertAlmostEqual(percentages["AAPL"], (900 / 1540) * 100, places=4)
        self.assertAlmostEqual(percentages["TSLA"], (500 / 1540) * 100, places=4)
        self.assertAlmostEqual(percentages["GOOGL"], (140 / 1540) * 100, places=4)
        self.assertAlmostEqual(sum(percentages.values()), 100.0, places=4)


if __name__ == "__main__":
    unittest.main(verbosity=2)
