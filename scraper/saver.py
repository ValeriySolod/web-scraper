import csv
import json
from pathlib import Path


def save_to_csv(data: list[dict], filename: str) -> None:
    Path(filename).parent.mkdir(parents=True, exist_ok=True)

    if not data:
        return

    with open(filename, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)


def save_to_json(data: list[dict], filename: str) -> None:
    Path(filename).parent.mkdir(parents=True, exist_ok=True)

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)