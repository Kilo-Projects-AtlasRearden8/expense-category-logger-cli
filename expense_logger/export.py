"""CSV export for expenses."""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Any

from .storage import load_expenses
from .totals import filter_by_month


CSV_HEADER = ["id", "date", "category", "amount", "note"]


def export_csv(
    data_file: Path,
    output_file: Path,
    month: str | None = None,
) -> int:
    """Write matching expenses to a CSV file. Returns the number of rows written."""
    expenses = load_expenses(data_file)
    rows = filter_by_month(expenses, month)
    output_file.parent.mkdir(parents=True, exist_ok=True)
    with output_file.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_HEADER)
        writer.writeheader()
        for expense in rows:
            writer.writerow(
                {
                    "id": expense.get("id", ""),
                    "date": expense.get("date", ""),
                    "category": expense.get("category", ""),
                    "amount": f"{float(expense.get('amount', 0)):.2f}",
                    "note": expense.get("note", ""),
                }
            )
    return len(rows)
