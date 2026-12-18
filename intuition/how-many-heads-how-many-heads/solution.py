def chance_of_heads(flips, heads, p):
    # flips: how many times the coin is flipped
    # heads: how many heads you want, exactly
    # p: the chance that one flip lands heads, e.g. 0.5 for a fair coin
    # return the chance of exactly that many heads
    k = min(heads, flips - heads)

    combinations = 1
    for i in range(1, k + 1):
        combinations = combinations * (flips - i + 1) // i

    tails = flips - heads
    probability = combinations * (p ** heads) * ((1 - p) ** tails)
    
    return probability
