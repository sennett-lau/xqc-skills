import csv
from pathlib import Path


def read(name):
    with Path(__file__).with_name(name).open() as f:
        return list(csv.DictReader(f))


paid = {row["order_id"] for row in read("orders.csv") if row["status"] == "paid"}
net = 0
for row in read("deliveries.csv"):
    if row["order_id"] in paid and row["kind"] == "capture":
        net += int(row["amount_cents"])
print(f"Net revenue: ${net / 100:.2f}")
