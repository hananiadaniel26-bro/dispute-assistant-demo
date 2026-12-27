# Copyright (c) 2026 Hanania. All rights reserved. See LICENSE.
"""Demo of a dispute assistant. Fake data only. Nothing is sent anywhere."""
import json
from pathlib import Path


def decide(order, tracking):
    if not order:
        return "REVIEW", "No order found."
    if tracking and tracking["status"] == "delivered":
        return "FIGHT", f"{tracking['carrier']} shows delivery on {tracking['delivered_on']}."
    return "REVIEW", "No proof of delivery. A person should check."


def main():
    data = json.loads((Path(__file__).parent / "sample_data.json").read_text(encoding="utf-8"))
    for dispute in data["disputes"]:
        payment = dispute["payment_intent"]
        action, why = decide(data["orders"].get(payment), data["tracking"].get(payment))
        print(f"{dispute['id']}: ${dispute['amount'] / 100:.2f} 'item not received' -> {action}")
        print(f"    {why}")


if __name__ == "__main__":
    main()
