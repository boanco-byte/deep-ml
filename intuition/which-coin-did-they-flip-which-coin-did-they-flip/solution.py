def most_likely_coin(flips, coins):
    # flips: what the magician threw, in order: 1 = heads, 0 = tails (a list)
    # coins: each coin's chance of landing heads, e.g. [0.3, 0.9] (a list)
    # return the position in coins of the coin most likely to have thrown these flips, e.g. 0
    n = len(coins)
    chances = [1.0] * n

    for flip in flips:
        for i in range(n):
            if flip == 1:
                chances[i] *= coins[i]
            else:
                chances[i] *= (1 - coins[i])
        
        max_c = max(chances)
        if max_c > 0:
            chances = [c / max_c for c in chances]

    return chances.index(max(chances))
