def clip_gradients_by_global_norm(gradients: list[list[float]], max_norm: float) -> list[list[float]]:
    """
    Clip gradients by global norm.
    
    Args:
        gradients: List of gradient arrays
        max_norm: Maximum allowed global norm
    
    Returns:
        List of clipped gradient arrays
    """
    total = sum(x * x for row in gradients for x in row)

    global_norm = total ** 0.5

    if global_norm > max_norm:
        c = max_norm / global_norm
        return [[x * c for x in row] for row in gradients]

    return gradients