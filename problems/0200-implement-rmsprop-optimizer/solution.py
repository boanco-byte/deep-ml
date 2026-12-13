def rmsprop_update(params: list[float], grads: list[float], cache: list[float], 
                   lr: float = 0.01, beta: float = 0.9, epsilon: float = 1e-8) -> tuple[list[float], list[float]]:
    """
    Perform RMSProp optimization update.
    
    Args:
        params: List of parameter values
        grads: List of gradients for each parameter
        cache: List of cache values (moving average of squared gradients)
        lr: Learning rate
        beta: Decay rate for moving average
        epsilon: Small constant for numerical stability
    
    Returns:
        Tuple of (updated_params, updated_cache)
    """
    
    updated_cache = [beta * c + (1 - beta) * g ** 2 for c, g in zip (cache, grads)]

    updated_params = [p - lr / (new_c ** 0.5 + epsilon) * g for p, new_c, g in zip(params, updated_cache, grads)]
    
    return (updated_params, updated_cache)