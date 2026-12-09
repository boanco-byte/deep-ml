def distance(a, b):
    total = sum(((x1 - x2) ** 2 for x1, x2 in zip(a, b)))

    return total ** 0.5