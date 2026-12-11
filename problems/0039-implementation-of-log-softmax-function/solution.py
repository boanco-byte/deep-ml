import numpy as np

def log_softmax(scores: np.ndarray) -> np.ndarray:
    max_score = np.max(scores)
    diff = scores - max_score
    return diff - np.log(np.sum(np.exp(diff)))