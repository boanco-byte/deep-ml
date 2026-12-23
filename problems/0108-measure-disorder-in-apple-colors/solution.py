def disorder(apples: list) -> float:
    """
    Compute the disorder in a basket of apples.
    """
    n = len(apples)
    max_k = max(apples)

    count = [0] * (max_k + 1)
    
    for i in range(n):
        count[apples[i]] += 1
    
    gini = 1
    for i in range(max_k + 1):
        gini -= (count[i] / n) ** 2

    return gini