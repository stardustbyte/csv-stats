import csv

rows = list(csv.DictReader(open("sales.csv", encoding="utf-8")))

totals = {}
for row in rows:
    dept = row["dept"]
    amount = float(row["amount"])
    if dept not in totals:
        totals[dept] = 0
    totals[dept] = totals[dept] + amount

for dept in totals:
    print(dept, totals[dept])
