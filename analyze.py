import csv
from pathlib import Path
from decimal import Decimal

DATA = Path("sales.csv")
OUT = Path("summary.txt")


def load_rows(path):
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def totals_by_dept(rows):
    totals = {}
    for row in rows:
        dept = row["dept"]
        amount = Decimal(row["amount"])
        totals[dept] = totals.get(dept, Decimal("0")) + amount
    return totals


def main():
    rows = load_rows(DATA)
    totals = totals_by_dept(rows)

    lines = []
    for dept, total in sorted(totals.items(), key=lambda kv: kv[1], reverse=True):
        lines.append(f"{dept:<12}{total:>10.2f}")

    top = max(totals, key=totals.get)
    lines.append("")
    lines.append(f"rows={len(rows)} top={top}")

    text = "\n".join(lines)
    print(text)
    OUT.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
