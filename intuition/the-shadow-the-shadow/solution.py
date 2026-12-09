def shadow(arrow, direction):
    # arrow, direction: [across, up], e.g. [3, 4] and [1, 0]
    # return how far the arrow's shadow reaches along the direction
    # (negative if it falls backward)
    dot_product = 0.0
    norm_sq = 0.0
    
    for a, d in zip(arrow, direction):
        dot_product += a * d
        norm_sq += d ** 2
        
    norm = norm_sq ** 0.5
    
    return dot_product / norm