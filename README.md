# Expense Category Logger

A small, friendly command-line tool for resellers and authors to keep track of
business expenses by category — shipping, supplies, advertising, software, and
whatever else you need. It adds up your monthly totals for you and exports a
CSV you can hand to your accountant or import into tax software.

Built and maintained by Asdale Dynamics, LLC.

No account, no subscription, no API keys, and no network access. Your expenses
stay in a plain JSON file on your own computer. Nothing is ever sent anywhere.

## Who this is for

If you sell on eBay or Amazon, publish on KDP, or run any kind of solo
small business, you probably just need to know: "What did I spend in March, and
what was it for?" This tool answers that without monthly fees, bank logins, or
spreadsheets that break when you mistype a formula.

## Usage

Run from this folder. Python 3.9 or newer is all you need.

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

**`add`** — Record a new expense. Amount and category are required.

```bash
python3 -m expense_logger add --amount 7.25 --category Supplies --note "packing tape"
```

Leave off `--date` to use today's date. Dates use `YYYY-MM-DD`.

**`totals`** — Show the total for each category, plus a grand total.

```bash
python3 -m expense_logger totals --month 2026-03
```

Leave off `--month` to see totals across every recorded month.

**`export`** — Write your expenses to a CSV file for tax prep.

```bash
python3 -m expense_logger export --output taxes.csv --month 2026-03
```

Leave off `--month` to export every expense you've ever recorded.

**`list`** — Print all recorded expenses for a month so you can review them.

```bash
python3 -m expense_logger list --month 2026-03
```

**`--data-file`** — Store expenses in a different JSON file (default:
`expenses.json` in the current folder).

```bash
python3 -m expense_logger --data-file /tmp/my-expenses.json add --amount 5.00 --category Shipping
```

### Install as a command (optional)

If you'd rather run it as `expense-category-logger` from anywhere:

```bash
pip install .
expense-category-logger add --amount 10.00 --category Shipping --note "tape"
```

## Data storage

Expenses live in `expenses.json` (or your `--data-file` path) as a plain JSON
list. Each record has:

- `id` — a unique identifier
- `amount` — the amount you spent
- `category` — the category you picked
- `note` — an optional reminder of what it was
- `date` — the date, `YYYY-MM-DD`

You can open that file in any text editor, back it up however you like, and
delete it whenever you're done. It's yours.

## Tests

```bash
python3 -m pytest
```

10 tests cover monthly totals by category, month filtering, rounding to the
cent, empty and missing files, input validation, and end-to-end CLI behavior.
Tests run offline with no secrets and no network access.

## About

Built by Asdale Dynamics, LLC (Dylan Asdale, Indiana) — beginner-friendly AI
education, books, and practical tools for authors, resellers, and small
businesses. Learn more at dylanasdale.github.io.

The tone here is the same as everything else Asdale Dynamics puts out: plain
English, step by step, never condescending. If something isn't clear, that's a
bug in the docs, not in you.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.
