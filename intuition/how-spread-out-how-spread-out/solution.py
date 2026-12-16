def spread(values):
    # values: a list of numbers
    # return how spread out they are (0 if all the same)
    mean = sum(values) / len(values)
    variance = sum((x - mean) ** 2 for x in values) / len(values)
    return variance ** 0.5
