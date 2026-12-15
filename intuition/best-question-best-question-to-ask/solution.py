import math

def split_score(left, right):
    h = lambda s: 0.0 if (n := len(s)) == 0 or (p := sum(x == "toxic" for x in s) / n) in (0, 1) else -(p * math.log2(p) + (1 - p) * math.log2(1 - p))
    total = len(left) + len(right)
    return 0.0 if not total else h(left + right) - (len(left) * h(left) + len(right) * h(right)) / total
