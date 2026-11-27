"""Monthly expense totals by category."""

from __future__ import annotations

from collections import defaultdict
from datetime import date
from pathlib import Path
from typing import Any

from .storage import load_expenses


def month_key(expense_date: str) -> str:
    """Return the YYYY-MM key for an ISO date string."""
    return expense_date[:7]


def filter_by_month(
    expenses: list[dict[str, Any]], month: str | None
) -> list[dict[str, Any]]:
    """Return expenses matching a YYYY-MM month, or all expenses when None."""
    if month is None:
        return list(expenses)
    try:
        date.fromisoformat(month + "-01")
    except ValueError as exc:
        raise ValueError(f"Invalid month {month!r}: use YYYY-MM") from exc
    return [e for e in expenses if month_key(str(e.get("date", ""))) == month]


def monthly_totals(
    expenses: list[dict[str, Any]], month: str | None = None
) -> dict[str, float]:
    """Return category -> total amount for the given month (or all months)."""
    totals: dict[str, float] = defaultdict(float)
    for expense in filter_by_month(expenses, month):
        category = str(expense.get("category", "Uncategorized"))
        totals[category] += float(expense.get("amount", 0))
    return {category: round(amount, 2) for category, amount in sorted(totals.items())}


def grand_total(expenses: list[dict[str, Any]], month: str | None = None) -> float:
    """Return the sum of all category totals for the given month."""
    return round(sum(monthly_totals(expenses, month).values()), 2)


def totals_from_file(
    data_file: Path, month: str | None = None
) -> tuple[dict[str, float], float]:
    """Load a data file and return (category totals, grand total)."""
    expenses = load_expenses(data_file)
    return monthly_totals(expenses, month), grand_total(expenses, month)
