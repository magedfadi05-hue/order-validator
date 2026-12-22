import validator

ORDERS = [
    {"order_id": "B001", "quantity": "2", "price": "150.0", "status": "paid"},
    {"order_id": "B002", "quantity": "1", "price": "99.5", "status": "Paid "},
    {"order_id": "B003", "quantity": "0", "price": "40", "status": "pending"},
    {"order_id": "B004", "quantity": "three", "price": "20", "status": "paid"},
    {"order_id": "B005", "quantity": "4", "price": "25", "status": "shipped"},
    {"order_id": "B006", "quantity": "2", "status": "paid"},
    {"order_id": "B007", "quantity": "5", "price": "-10", "status": "pending"},
    {"order_id": "B008", "quantity": "3", "price": "80", "status": "refunded"},
    {"order_id": "B009", "quantity": "1", "price": "500", "status": "PENDING"},
    {"order_id": "B010", "quantity": "10", "price": "12.5", "status": "cancelled"},
]


def main():
    valid_orders = []
    rejected = []

    for order in ORDERS:
        order_id = order.get("order_id", "UNKNOWN")
        try:
            cleaned = validator.validate_order(order)
        except ValueError as error:
            rejected.append((order_id, str(error)))
        except KeyError as error:
            rejected.append((order_id, f"missing field {error}"))
        else:
            valid_orders.append(cleaned)

    paid_revenue, status_counts = validator.summarize(valid_orders)

    size_counts = {"large": 0, "medium": 0, "small": 0}
    for order in valid_orders:
        size = validator.classify_order(order["total"])
        size_counts[size] = size_counts.get(size, 0) + 1

    print("=== Order Validation Report ===")
    print(f"Orders checked: {len(ORDERS)}")
    print(f"Valid orders: {len(valid_orders)}")
    print(f"Rejected orders: {len(rejected)}")
    print(f"Paid revenue: {paid_revenue}")
    print(
        "Valid orders per status: "
        f"paid {status_counts.get('paid', 0)} / "
        f"shipped {status_counts.get('shipped', 0)} / "
        f"pending {status_counts.get('pending', 0)} / "
        f"cancelled {status_counts.get('cancelled', 0)}"
    )
    print(
        "Valid orders per size: "
        f"large {size_counts.get('large', 0)} / "
        f"medium {size_counts.get('medium', 0)} / "
        f"small {size_counts.get('small', 0)}"
    )
    print("Rejected details:")
    for order_id, reason in rejected:
        print(f"  - {order_id}: {reason}")


if __name__ == "__main__":
    main()