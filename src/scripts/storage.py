#"""Funciones para lectura/escritura CSV simples."""
from __future__ import annotations
import csv
from pathlib import Path
from typing import Dict, List

DATA_DIR = Path(__file__).resolve().parents[2] / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)


def append_row(csv_path: Path, row: Dict[str, str]):
    """Append a row (dict) to a CSV file. Writes header if file does not exist."""
    # Ensure parent dir exists
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    file_exists = csv_path.exists()

    # If file exists, use its header to keep CSV columns stable.
    if file_exists:
        # Read existing header
        with open(csv_path, mode='r', encoding='utf-8', newline='') as rf:
            reader = csv.reader(rf)
            try:
                header = next(reader)
            except StopIteration:
                header = list(row.keys())

        # Ensure we open in append mode to add the new row
        with open(csv_path, mode='a', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=header)
            # Map row to existing header (missing keys become empty strings)
            safe_row = {k: row.get(k, '') for k in header}
            writer.writerow(safe_row)
    else:
        # If file does not exist, create it with the row's keys as header
        with open(csv_path, mode='w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=list(row.keys()))
            writer.writeheader()
            writer.writerow(row)


def read_csv(csv_path: Path) -> List[Dict[str, str]]:
    """Read CSV and return list of dicts. If file missing, returns empty list."""
    if not csv_path.exists():
        return []
    with open(csv_path, mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        return [row for row in reader]
