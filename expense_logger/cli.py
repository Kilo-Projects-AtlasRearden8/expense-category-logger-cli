"""Command-line interface for the expense category logger."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .export import export_csv
from .storage import DEFAULT_DATA_FILE, add_expense, load_expenses
from .totals import monthly_totals, totals_from_file
from . import __version__


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="expense-category-logger",
        description="Local-first expense logger for resellers and authors. "
        "Stores expenses in a JSON file and reports monthly totals by category.",
    )
    parser.add_argument(
        "--version", action="version", version=f"%(prog)s {__version__}"
    )
    parser.add_argument(
        "--data-file",
        type=Path,
        default=DEFAULT_DATA_FILE,
        help="Path to the JSON data file (default: expenses.json in the current folder)",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    add_p = sub.add_parser("add", help="Add a new expense")
    add_p.add_argument("--amount", type=float, required=True, help="Expense amount")
    add_p.add_argument("--category", required=True, help="Expense category")
    add_p.add_argument("--note", default="", help="Optional note")
    add_p.add_argument(
        "--date", default=None, help="Date in YYYY-MM-DD (default: today)"
    )

    totals_p = sub.add_parser("totals", help="Show monthly totals by category")
    totals_p.add_argument(
        "--month", default=None, help="Month in YYYY-MM (default: all months)"
    )

    export_p = sub.add_parser("export", help="Export expenses to CSV")
    export_p.add_argument("--output", required=True, type=Path, help="Output CSV path")
    export_p.add_argument(
        "--month", default=None, help="Month in YYYY-MM (default: all months)"
    )

    list_p = sub.add_parser("list", help="List recorded expenses")
    list_p.add_argument(
        "--month", default=None, help="Month in YYYY-MM (default: all months)"
    )

    return parser


def cmd_add(args: argparse.Namespace) -> int:
    expense = add_expense(
        amount=args.amount,
        category=args.category,
        note=args.note,
        date=args.date,
        data_file=args.data_file,
    )
    print(
        f"Added {expense['category']}: {expense['amount']:.2f} on {expense['date']}"
    )
    return 0


def cmd_totals(args: argparse.Namespace) -> int:
    category_totals, total = totals_from_file(args.data_file, args.month)
    label = args.month or "all months"
    if not category_totals:
        print(f"No expenses recorded for {label}.")
        return 0
    print(f"Totals for {label}:")
    for category in sorted(category_totals):
        print(f"  {category}: {category_totals[category]:.2f}")
    print(f"  Grand total: {total:.2f}")
    return 0


def cmd_export(args: argparse.Namespace) -> int:
    count = export_csv(args.data_file, args.output, args.month)
    label = args.month or "all months"
    print(f"Exported {count} expense(s) for {label} to {args.output}")
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    from .totals import filter_by_month

    expenses = filter_by_month(load_expenses(args.data_file), args.month)
    label = args.month or "all months"
    if not expenses:
        print(f"No expenses recorded for {label}.")
        return 0
    print(f"Expenses for {label}:")
    for expense in expenses:
        print(
            f"  {expense['date']}  {expense['category']:<14} "
            f"{expense['amount']:>8.2f}  {expense['note']}"
        )
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)
    if args.command == "add":
        return cmd_add(args)
    if args.command == "totals":
        return cmd_totals(args)
    if args.command == "export":
        return cmd_export(args)
    if args.command == "list":
        return cmd_list(args)
    parser.error("unknown command")
    return 2


if __name__ == "__main__":
    sys.exit(main())
