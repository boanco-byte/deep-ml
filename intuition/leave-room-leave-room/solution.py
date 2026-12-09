def safety(points, labels, line):
    # points: [x, y] for each animal
    # labels: +1 for a sheep, -1 for a goat
    # line: [w1, w2, b], the fence w1*x + w2*y + b = 0 (positive side = sheep)
    # return how safely the fence separates them, negative if any are on the wrong side
    w1, w2, b = line
    norm = (w1 ** 2 + w2 ** 2) ** 0.5
    result = float('inf')
    for (x, y), label in zip(points, labels):
        margin = ((w1 * x + w2 * y + b) * label) / norm
        result = min(result, margin)
        
    return result