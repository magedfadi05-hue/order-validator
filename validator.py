ALLOWED_STATUSES = {"paid", "pending", "shipped", "cancelled"}


def validate_order(order):
    order_id = order["order_id"]
    quantity = int(order["quantity"])
    price = float(order["price"])
    status = order["status"].strip().lower()

    if quantity <= 0:
        raise ValueError(f"Invalid quantity={quantity} for order {order_id}")
    if price <= 0:
        raise ValueError(f"Invalid price={price} for order {order_id}")
    if status not in ALLOWED_STATUSES:
        raise ValueError(f"Invalid status={status!r} for order {order_id}")

    return {
        "order_id": order_id,
        "quantity": quantity,
        "price": price,
        "status": status,
        "total": round(quantity * price, 2),
    }


def classify_order(total):
    if total >= 500:
        return "large"
    elif total >= 200:
        return "medium"
    return "small"


def summarize(valid_orders):
    paid_revenue = 0.0
    status_counts = {}

    for order in valid_orders:
        status = order["status"]
        status_counts[status] = status_counts.get(status, 0) + 1
        if status == "paid":
            paid_revenue += order["total"]

    return round(paid_revenue, 2), status_counts