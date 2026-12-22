"""The receipt of Pizzeria Pomodoro.

It works, and it has tests. It was also written in a hurry, the night before the opening.
"""


def receipt(order, student, delivery):
    """Return the receipt for an order, as text."""
    receipt = []
    subtotal = 0
    # order is a list of (pizza, size, extras)
    for pizza in order:
        price = pizza_price(pizza[0], pizza[1])
        extra_cost = 0
        for extra in pizza[2]:
            if extra == "prosciutto" or extra == "bufala":
                extra_cost += 25
            else:
                extra_cost += 10
        if pizza[1] == "family":
            extra_cost = extra_cost * 2
        receipt.append(
            (pizza[1].capitalize() + " " + pizza[0]).ljust(28) + f"{price + extra_cost:8.2f}"
        )
        if len(pizza[2]) > 0:
            receipt.append("  + " + ", ".join(pizza[2]))
        subtotal = subtotal + price + extra_cost
    receipt.append("-" * 36)
    receipt.append("Subtotal".ljust(28) + f"{subtotal:8.2f}")
    # 10 % off for students and seniors
    if student and subtotal > 0:
        d = subtotal * 0.1
        receipt.append("Student discount".ljust(28) + f"{-d:8.2f}")
        subtotal = subtotal - d
    if delivery:
        if subtotal >= 300:
            receipt.append("Delivery".ljust(28) + f"{0:8.2f}")
        else:
            receipt.append("Delivery".ljust(28) + f"{49:8.2f}")
            subtotal = subtotal + 49
    receipt.append("=" * 36)
    receipt.append("Total".ljust(28) + f"{subtotal:8.2f}")
    receipt.append("of which VAT".ljust(28) + f"{subtotal - subtotal / 1.12:8.2f}")
    return "\n".join(receipt)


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
