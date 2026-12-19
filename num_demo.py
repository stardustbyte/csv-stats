totals = {"appliance": 4556.00, "digital": 3196.00, "book": 317.80}

for a1 in totals:
    if totals[a1] > 1000:
        print(a1, totals[a1])
