def chance_of_total(total, sides_a, sides_b):
    # total: the sum the two dice should add up to
    # sides_a, sides_b: how many faces each die has (6 for an ordinary die), numbered from 1
    # return the chance that one roll of the two dice adds up to total
    start = max(1, total - sides_b)
    end = min(sides_a, total - 1)

    cnt = max(0, end - start + 1)

    return cnt / (sides_a * sides_b)
