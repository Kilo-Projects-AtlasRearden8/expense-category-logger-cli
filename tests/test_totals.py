"""Tests for monthly totals by category."""

from datetime import date
from pathlib import Path

import pytest

from expense_logger.storage import add_expense, load_expenses
from expense_logger.totals import grand_total, monthly_totals, totals_from_file


def _expense_file(tmp_path: Path) -> Path:
    return tmp_path / "expenses.json"


def test_monthly_totals_group_by_category(tmp_path: Path) -> None:
    data_file = _expense_file(tmp_path)
    add_expense(12.50, "Shipping", "bubble mailers", "2026-03-05", data_file)
    add_expense(7.25, "Shipping", "tape", "2026-03-10", data_file)
    add_expense(50.00, "Advertising", "KDP ads", "2026-03-12", data_file)
    add_expense(20.00, "Supplies", "paper", "2026-04-01", data_file)

    totals, total = totals_from_file(data_file, "2026-03")
    assert totals == {"Advertising": 50.0, "Shipping": 19.75}
    assert total == 69.75


def test_totals_ignore_other_months(tmp_path: Path) -> None:
    data_file = _expense_file(tmp_path)
    add_expense(100.00, "Shipping", "march", "2026-03-01", data_file)
    add_expense(300.00, "Shipping", "april", "2026-04-01", data_file)

    totals, total = totals_from_file(data_file, "2026-03")
    assert totals == {"Shipping": 100.0}
    assert total == 100.0


def test_totals_all_months_when_none(tmp_path: Path) -> None:
    data_file = _expense_file(tmp_path)
    add_expense(10.00, "Shipping", "a", "2026-03-01", data_file)
    add_expense(20.00, "Ads", "b", "2026-04-01", data_file)

    totals, total = totals_from_file(data_file)
    assert totals == {"Ads": 20.0, "Shipping": 10.0}
    assert total == 30.0


def test_empty_file_returns_zero_totals(tmp_path: Path) -> None:
    data_file = _expense_file(tmp_path)
    data_file.write_text("[]\n", encoding="utf-8")

    totals, total = totals_from_file(data_file, "2026-03")
    assert totals == {}
    assert total == 0.0


def test_missing_file_returns_zero_totals(tmp_path: Path) -> None:
    data_file = _expense_file(tmp_path)  # never created

    totals, total = totals_from_file(data_file, "2026-03")
    assert totals == {}
    assert total == 0.0


def test_amounts_rounded_to_cents(tmp_path: Path) -> None:
    data_file = _expense_file(tmp_path)
    add_expense(10.005, "Shipping", "rounding", "2026-03-01", data_file)
    add_expense(10.005, "Shipping", "rounding", "2026-03-02", data_file)

    totals, total = totals_from_file(data_file, "2026-03")
    assert totals == {"Shipping": 20.02}
    assert total == 20.02


def test_invalid_month_raises(tmp_path: Path) -> None:
    data_file = _expense_file(tmp_path)
    with pytest.raises(ValueError, match="Invalid month"):
        monthly_totals(load_expenses(data_file), "not-a-month")


def test_invalid_date_rejected(tmp_path: Path) -> None:
    data_file = _expense_file(tmp_path)
    with pytest.raises(ValueError, match="Invalid date"):
        add_expense(5.00, "Shipping", "bad", "2026-13-99", data_file)


def test_negative_amount_rejected(tmp_path: Path) -> None:
    data_file = _expense_file(tmp_path)
    with pytest.raises(ValueError, match="Amount must be zero or greater"):
        add_expense(-5.00, "Shipping", "bad", "2026-03-01", data_file)


def test_persisted_expenses_reload(tmp_path: Path) -> None:
    data_file = _expense_file(tmp_path)
    add_expense(42.00, "Ads", "persist check", "2026-03-01", data_file)
    reloaded = load_expenses(data_file)
    assert len(reloaded) == 1
    assert reloaded[0]["category"] == "Ads"
    assert reloaded[0]["amount"] == 42.0
    assert reloaded[0]["date"] == "2026-03-01"
