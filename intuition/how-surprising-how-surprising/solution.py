import math

def uncertainty(chances):
    # chances: one chance per outcome, adding up to 1
    # return how uncertain the outcome is (0 = you already know)
    entropy = [-c * math.log2(c) for c in chances if c > 0]
    return sum(entropy)
