"""The receipt of Pizzeria Pomodoro.

It works, and it has tests. It was also written in a hurry, the night before the opening.
"""

DELIVERY_FEE = 49
FREE_DELIVERY_FROM = 300

STUDENT_DISCOUNT_RATE = 0.10
VAT_RATE = 0.12

PREMIUM_EXTRAS_PRICE = 25
STANDARD_EXTRAS_PRICE = 10

RECEIPT_WIDTH = 36


def receipt(order, student, delivery):
    """Return the receipt for an order, as text."""
    receipt_lines = []
    subtotal = 0

    """Order is a list of (pizza, size, extras)."""
    for pizza, size, extras in order:
        price = pizza_price(pizza, size)
        extra_cost = 0

        for extra in extras:
            if extra == "prosciutto" or extra == "bufala":
                extra_cost += PREMIUM_EXTRAS_PRICE
            else:
                extra_cost += STANDARD_EXTRAS_PRICE

        if size == "family":
            extra_cost = extra_cost * 2

        receipt_lines.append(
            (size.capitalize() + " " + pizza).ljust(28) + f"{price + extra_cost:8.2f}"
        )

        if len(extras) > 0:
            receipt_lines.append("  + " + ", ".join(extras))

        subtotal = subtotal + price + extra_cost

    receipt_lines.append("-" * RECEIPT_WIDTH)
    receipt_lines.append("Subtotal".ljust(28) + f"{subtotal:8.2f}")

    # 10 % off for students
    student_discount = 0

    if student and subtotal > 0:
        student_discount = subtotal * STUDENT_DISCOUNT_RATE
        receipt_lines.append("Student discount".ljust(28) + f"{-student_discount:8.2f}")

    discounted_total = subtotal - student_discount

    delivery_fee = 0

    if delivery:
        if discounted_total >= FREE_DELIVERY_FROM:
            receipt_lines.append("Delivery".ljust(28) + f"{0:8.2f}")
        else:
            delivery_fee = DELIVERY_FEE
            receipt_lines.append("Delivery".ljust(28) + f"{delivery_fee:8.2f}")

    total = discounted_total + delivery_fee

    receipt_lines.append("=" * RECEIPT_WIDTH)
    receipt_lines.append("Total".ljust(28) + f"{total:8.2f}")
    receipt_lines.append("of which VAT".ljust(28) + f"{total - total / (1 + VAT_RATE):8.2f}")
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

    return price
