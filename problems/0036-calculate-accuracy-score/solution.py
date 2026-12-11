import numpy as np

def accuracy_score(y_true, y_pred):
    diff = abs(y_true - y_pred)
    return 1 - np.sum(diff) / len(diff)