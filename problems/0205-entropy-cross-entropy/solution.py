import numpy as np

def entropy_and_cross_entropy(P: list[float], Q: list[float]) -> tuple[float, float]:
    """
    Compute entropy of P and cross-entropy between P and Q.
    
    Args:
        P: True probability distribution
        Q: Predicted probability distribution
    
    Returns:
        Tuple of (entropy H(P), cross-entropy H(P,Q))
    """
    P = np.array(P, dtype = float)
    Q = np.array(Q, dtype = float)

    mask_p = P > 0
    entropy = -np.sum(P[mask_p] * np.log(P[mask_p]))

    if np.any((P > 0) & (Q == 0)):
        cross_entropy = float("inf")
    else:
        cross_entropy = -np.sum(P[mask_p] * np.log(Q[mask_p]))

    return (entropy, cross_entropy)