import validator


def run_checks():
    # Hand check (a): 2 * 150.0 = 300.0, status 'paid'
    sample = {"order_id": "T1", "quantity": "2", "price": "150.0", "status": "paid"}
    print(validator.validate_order(sample)["total"] == 300.0)

    # Hand check (b): 500 >= 500 -> 'large'
    print(validator.classify_order(500) == "large")

    # Hand check (c): 200 <= 499.99 < 500 -> 'medium'
    print(validator.classify_order(499.99) == "medium")

    # Hand check (d): quantity '0' -> ValueError
    raised = False
    try:
        validator.validate_order(
            {"order_id": "T2", "quantity": "0", "price": "50", "status": "paid"}
        )
    except ValueError:
        raised = True
    print(raised)

    # Hand check (e): empty list -> (0.0, {})
    print(validator.summarize([]) == (0.0, {}))


if __name__ == "__main__":
    run_checks()