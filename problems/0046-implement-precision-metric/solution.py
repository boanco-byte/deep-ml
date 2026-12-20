import numpy as np
def precision(y_true, y_pred):
    mask = y_pred == 1
    y_mask = y_true[mask]

    if len(y_mask) == 0:
        return 0

    tp = fp = 0
    for y in y_mask:
        if y == 0:
            fp += 1
        else:
            tp += 1
    
    return tp / (tp + fp)