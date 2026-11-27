"""End-to-end CLI smoke tests run via subprocess."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

CLI = [sys.executable, "-m", "expense_logger"]


def run(args: list[str], data_file: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        CLI + ["--data-file", str(data_file)] + args,
        capture_output=True,
        text=True,
    )


def test_cli_add_then_totals_then_export(tmp_path: Path) -> None:
    data_file = tmp_path / "expenses.json"

    add = run(
        ["add", "--amount", "12.50", "--category", "Shipping", "--note", "bubble mailers", "--date", "2026-03-05"],
        data_file,
    )
    assert add.returncode == 0, add.stderr
    assert "Added Shipping: 12.50 on 2026-03-05" in add.stdout

    totals = run(["totals", "--month", "2026-03"], data_file)
    assert totals.returncode == 0, totals.stderr
    assert "Shipping: 12.50" in totals.stdout
    assert "Grand total: 12.50" in totals.stdout

    out_csv = tmp_path / "march.csv"
    export = run(["export", "--output", str(out_csv), "--month", "2026-03"], data_file)
    assert export.returncode == 0, export.stderr
    assert out_csv.exists()
    rows = out_csv.read_text(encoding="utf-8").splitlines()
    assert rows[0] == "id,date,category,amount,note"
    assert len(rows) == 2  # header + one expense
    assert "Shipping,12.50" in rows[1]


def test_cli_totals_all_months(tmp_path: Path) -> None:
    data_file = tmp_path / "expenses.json"
    run(["add", "--amount", "5.00", "--category", "Ads", "--date", "2026-03-01"], data_file)
    run(["add", "--amount", "10.00", "--category", "Ads", "--date", "2026-04-01"], data_file)

    totals = run(["totals"], data_file)
    assert totals.returncode == 0
    assert "Ads: 15.00" in totals.stdout
    assert "Grand total: 15.00" in totals.stdout


def test_cli_help_prints_version_and_usage(tmp_path: Path) -> None:
    data_file = tmp_path / "expenses.json"
    help_out = run(["--help"], data_file)
    assert help_out.returncode == 0
    assert "expense-category-logger" in help_out.stdout
    for command in ("add", "totals", "export", "list"):
        assert command in help_out.stdout


def test_cli_rejects_bad_amount(tmp_path: Path) -> None:
    data_file = tmp_path / "expenses.json"
    bad = run(["add", "--amount", "-5.00", "--category", "Shipping"], data_file)
    assert bad.returncode != 0


def test_data_file_is_valid_json(tmp_path: Path) -> None:
    data_file = tmp_path / "expenses.json"
    run(["add", "--amount", "3.25", "--category", "Supplies", "--date", "2026-03-01"], data_file)
    stored = json.loads(data_file.read_text(encoding="utf-8"))
    assert isinstance(stored, list)
    assert len(stored) == 1
    assert stored[0]["category"] == "Supplies"
    assert stored[0]["amount"] == 3.25
