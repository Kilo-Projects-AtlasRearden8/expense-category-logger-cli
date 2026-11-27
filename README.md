# Expense Category Logger

A tiny, local-first Python CLI for resellers and authors to log business expenses
by category, see monthly totals, and export CSV for tax prep. Built and
maintained by Asdale Dynamics, LLC.

No account, no subscription, no API keys, and no network access. Your data stays
in a JSON file on your own machine.

## Usage

Run from this folder:

```bash
python3 -m expense_logger add --amount 12.50 --category Shipping --note "bubble mailers" --date 2026-03-05
python3 -m expense_logger add --amount 50.00 --category Advertising --note "KDP ads" --date 2026-03-12
python3 -m expense_logger totals --month 2026-03
python3 -m expense_logger export --output march-2026.csv --month 2026-03
```

Example output:

```
Totals for 2026-03:
  Advertising: 50.00
  Shipping: 12.50
  Grand total: 62.50
```

### Commands

`add` — Record a new expense (amount is required, category is required):

```bash
python3 -m expense_logger add --amount 7.25 --category Supplies --note "packing tape"
```

Omit `--date` to use today's date.

`totals` — Show category totals and grand total for a month:

```bash
python3 -m expense_logger totals --month 2026-03
```

Omit `--month` for all-time totals.

`export` — Write matching expenses to a CSV file:

```bash
python3 -m expense_logger export --output taxes.csv --month 2026-03
```

Omit `--month` to export every recorded expense.

`list` — Print recorded expenses for a month (or all months):

```bash
python3 -m expense_logger list --month 2026-03
```

`--data-file` — Use a different JSON storage file (default: `expenses.json` in
the current folder):

```bash
python3 -m expense_logger --data-file /tmp/my-expenses.json add --amount 5.00 --category Shipping
```

## Data storage

Expenses are stored as a JSON list in `expenses.json` (or your `--data-file`
path) in the current folder. Each record has `id`, `amount`, `category`, `note`,
and `date` (YYYY-MM-DD). Nothing is ever sent anywhere.

## Tests

```bash
python3 -m pytest
```

10 tests cover monthly totals by category, month filtering, rounding, empty and
missing files, and input validation. Tests run offline with no secrets and no
network access.

## About

Built by Asdale Dynamics, LLC (Dylan Asdale, Indiana) — beginner-friendly AI
education, books, and practical tools for authors, resellers, and small
businesses. Learn more at dylanasdale.github.io.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.
