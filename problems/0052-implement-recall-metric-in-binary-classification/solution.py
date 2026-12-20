import numpy as np

def recall(y_true, y_pred):
    """
    Calculate the recall metric for binary classification.
    
    Args:
        y_true: Array of true binary labels (0 or 1)
        y_pred: Array of predicted binary labels (0 or 1)
    
    Returns:
        Recall value as a float
    """
    mask = (y_true == 1)
    total_positives = mask.sum()

    if total_positives == 0:
        return 0.0

    tp = (y_pred[mask] == 1).sum()
    return float(tp / total_positives)
