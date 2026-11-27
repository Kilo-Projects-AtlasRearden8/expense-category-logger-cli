"""Local JSON storage for expenses."""

from __future__ import annotations

import json
import os
import uuid
from pathlib import Path
from typing import Any

DEFAULT_DATA_FILE = Path("expenses.json")


def _new_expense_id() -> str:
    return uuid.uuid4().hex


def load_expenses(data_file: Path = DEFAULT_DATA_FILE) -> list[dict[str, Any]]:
    """Load all expenses from the JSON data file.

    Returns an empty list when the file does not exist or is empty.
    """
    if not data_file.exists():
        return []
    text = data_file.read_text(encoding="utf-8").strip()
    if not text:
        return []
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Data file {data_file} is not valid JSON: {exc}") from exc
    if not isinstance(data, list):
        raise ValueError(f"Data file {data_file} must contain a JSON list")
    return [dict(item) for item in data]


def save_expenses(expenses: list[dict[str, Any]], data_file: Path = DEFAULT_DATA_FILE) -> None:
    """Persist the full expense list to the JSON data file."""
    data_file.parent.mkdir(parents=True, exist_ok=True)
    data_file.write_text(json.dumps(expenses, indent=2) + "\n", encoding="utf-8")


def add_expense(
    amount: float,
    category: str,
    note: str = "",
    date: str | None = None,
    data_file: Path = DEFAULT_DATA_FILE,
) -> dict[str, Any]:
    """Append a validated expense and save it to the data file."""
    from datetime import date as date_class

    expense_date = date or date_class.today().isoformat()
    try:
        date_class.fromisoformat(expense_date)
    except ValueError as exc:
        raise ValueError(f"Invalid date {expense_date!r}: use YYYY-MM-DD") from exc

    if amount < 0:
        raise ValueError("Amount must be zero or greater")
    category = category.strip()
    if not category:
        raise ValueError("Category is required")

    expenses = load_expenses(data_file)
    expense: dict[str, Any] = {
        "id": _new_expense_id(),
        "amount": round(float(amount), 2),
        "category": category,
        "note": note.strip(),
        "date": expense_date,
    }
    expenses.append(expense)
    save_expenses(expenses, data_file)
    return expense
