statuses = [
    "paid",
    "pending",
    "paid",
    "cancelled",
    "paid",
    "pending",
    "paid"
]
statistics = {}
status = "paid"
for status in statuses:
    if status in statistics:
        statistics[status] += 1
    else:
        statistics[status] = 1
for key, value in statistics.items():
    print(f"{key}: {value}")