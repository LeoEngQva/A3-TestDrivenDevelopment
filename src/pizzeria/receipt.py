"""The receipt of Pizzeria Pomodoro.

It works, and it has tests. It was also written in a hurry, the night before the opening.
"""


def receipt(order, student, delivery):
    """Return the receipt for an order, as text."""
    receipt_lines = []
    subtotal = 0

    # order is a list of (pizza, size, extras)
    for order_item in order:
        price = pizza_price(order_item[0], order_item[1])
        extra_cost = 0

        for extra in order_item[2]:
            if extra == "prosciutto" or extra == "bufala":
                extra_cost += 25
            else:
                extra_cost += 10

        if order_item[1] == "family":
            extra_cost = extra_cost * 2

        receipt_lines.append(
            (order_item[1].capitalize() + " " + order_item[0]).ljust(28)
            + f"{price + extra_cost:8.2f}"
        )

        if len(order_item[2]) > 0:
            receipt_lines.append("  + " + ", ".join(order_item[2]))

        subtotal = subtotal + price + extra_cost

    receipt_lines.append("-" * 36)
    receipt_lines.append("Subtotal".ljust(28) + f"{subtotal:8.2f}")

    # 10 % off for students and seniors
    student_discount = 0

    if student and subtotal > 0:
        student_discount = subtotal * 0.1
        receipt_lines.append("Student discount".ljust(28) + f"{-student_discount:8.2f}")

    discounted_total = subtotal - student_discount

    delivery_fee = 0

    if delivery:
        if discounted_total >= 300:
            receipt_lines.append("Delivery".ljust(28) + f"{0:8.2f}")
        else:
            delivery_fee = 49
            receipt_lines.append("Delivery".ljust(28) + f"{delivery_fee:8.2f}")

    total = discounted_total + delivery_fee

    receipt_lines.append("=" * 36)
    receipt_lines.append("Total".ljust(28) + f"{total:8.2f}")
    receipt_lines.append("of which VAT".ljust(28) + f"{total - total / 1.12:8.2f}")
    return "\n".join(receipt_lines)


def pizza_price(pizza, size):
    """Return the price of a pizza."""
    if pizza == "margherita":
        price = 85
    elif pizza == "vesuvio" or pizza == "funghi":
        price = 95
    elif pizza == "capricciosa":
        price = 105
    elif pizza == "quattro stagioni":
        price = 115
    else:
        raise ValueError("No such pizza: " + pizza)
    if size == "small":
        price = price * 0.8
    elif size == "family":
        price = price * 2
    # x = x * 1.25 for the big one, if we get bigger boxes
    return price
