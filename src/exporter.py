import csv
import json
from pathlib import Path


def save_to_csv(records: list[dict], filepath: Path) -> None:
    if not records:
        return
    filepath.parent.mkdir(parents=True, exist_ok=True)
    with filepath.open(mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=records[0].keys())
        writer.writeheader()
        writer.writerows(records)


def save_to_json(records: list[dict], filepath: Path) -> None:
    filepath.parent.mkdir(parents=True, exist_ok=True)
    with filepath.open(mode="w", encoding="utf-8") as f:
        json.dump(records, f, indent=2, ensure_ascii=False)