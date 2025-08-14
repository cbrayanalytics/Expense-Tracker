import csv
from pathlib import Path
from typing import List, Dict


def write_expenses(data: List[Dict], base_filename: str = "expenses") -> None:
    """
    Write a list of expense records to a CSV file.

    The file will always be named `{base_filename}.csv` and stored
    in the current working directory. If it exists, new records are appended.
    If it does not exist, the file is created with a header row.

    Args:
        data (List[Dict]): List of expense entries, each with the same keys.
        base_filename (str): Base name for the file (default is 'expenses').

    Raises:
        ValueError: If `data` is empty.
        OSError: If writing to the file fails.
    """

    if not data:
        raise ValueError("Data list is empty. No expenses to write.")

    fieldnames = list(data[0].keys())
    file_path = Path.cwd() / f"{base_filename}.csv"

    try:
        if file_path.exists():
            with file_path.open(mode="a", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writerows(data)
        else:
            with file_path.open(mode="w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(data)

        print(f"Personal expenses saved to: {file_path.resolve()}")

    except OSError as e:
        print(f"Error saving file {file_path}: {e}")
        raise
