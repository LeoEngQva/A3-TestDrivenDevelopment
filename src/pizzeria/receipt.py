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


MENU = {
    "margherita": 85,
    "vesuvio": 95,
    "funghi": 95,
    "capricciosa": 105,
    "quattro stagioni": 115,
}

SIZE_MULTIPLIERS = {
    "small": 0.8,
    "family": 2,
}


def receipt(order, student, delivery):
    """Return the receipt for an order, as text."""
    receipt_lines = []
    subtotal = 0

    """Order is a list of (pizza, size, extras)."""
    for pizza, size, extras in order:
        price = pizza_price(pizza, size)
        extra_cost = extras_price(size, extras)

        receipt_lines.extend(pizza_receipt_lines(pizza, size, extras, price + extra_cost))

        subtotal = subtotal + price + extra_cost

    receipt_lines.append("-" * RECEIPT_WIDTH)
    receipt_lines.append(line("Subtotal", subtotal))

    student_discount = student_discount_amount(subtotal, student)

    if student_discount > 0:
        receipt_lines.append(line("Student discount", -student_discount))

    discounted_total = subtotal - student_discount

    delivery_cost = 0

    if delivery:
        delivery_cost = delivery_fee(discounted_total)
        receipt_lines.append(line("Delivery", delivery_cost))

    total = discounted_total + delivery_cost

    receipt_lines.append("=" * RECEIPT_WIDTH)
    receipt_lines.append(line("Total", total))
    receipt_lines.append(line("of which VAT", included_vat(total)))
    return "\n".join(receipt_lines)


def included_vat(total):
    return total - total / (1 + VAT_RATE)


def student_discount_amount(subtotal, student):
    if student and subtotal > 0:
        return subtotal * STUDENT_DISCOUNT_RATE
    return 0


def pizza_receipt_lines(pizza, size, extras, price):
    """Return the receipt lines for one pizza."""
    lines = [line(size.capitalize() + " " + pizza, price)]

    if extras:
        lines.append("  + " + ", ".join(extras))

    return lines


def delivery_fee(total):
    if total >= FREE_DELIVERY_FROM:
        return 0
    return DELIVERY_FEE


def extras_price(size, extras):
    extra_cost = 0
    for extra in extras:
        if extra == "prosciutto" or extra == "bufala":
            extra_cost += PREMIUM_EXTRAS_PRICE
        else:
            extra_cost += STANDARD_EXTRAS_PRICE

    if size == "family":
        extra_cost = extra_cost * 2
    return extra_cost


def pizza_price(pizza, size):
    """Return the price of a pizza."""
    if pizza not in MENU:
        raise ValueError("No such pizza: " + pizza)

    price = MENU[pizza]
    multiplier = SIZE_MULTIPLIERS.get(size, 1)

    return price * multiplier


def line(text: str, amount: float):
    """Return a line of the receipt: the text, then the amount, right-aligned"""
    return text.ljust(28) + f"{amount:8.2f}"
