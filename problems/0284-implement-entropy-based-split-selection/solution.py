import numpy as np

def calc_entropy(y: np.ndarray) -> float:
    if len(y) == 0:
        return 0.0
    _, counts = np.unique(y, return_counts=True)
    probs = counts / len(y)
    return -np.sum(probs * np.log2(probs))
    
def entropy_split_selection(X: np.ndarray, y: np.ndarray) -> tuple:
    """
    Find the best feature and threshold for splitting based on information gain.
    
    Args:
        X: Feature matrix of shape (n_samples, n_features)
        y: Labels of shape (n_samples,)
    
    Returns:
        Tuple of (best_feature_index, best_threshold, best_info_gain)
    """
    base_entropy = calc_entropy(y)
    n_samples, n_features = np.shape(X)

    best_feature_index = 0
    best_threshold = 0.0
    best_info_gain = -1.0

    for feature_idx in range(n_features):
        unique_values = np.unique(X[:, feature_idx])
        n = len(unique_values)

        for i in range(n - 1):
            threshold = (unique_values[i] + unique_values[i + 1]) / 2

            mask_values = X[:, feature_idx] > threshold

            y_left = y[~mask_values]
            y_right = y[mask_values]
            
            left_entropy = calc_entropy(y_left)
            right_entropy = calc_entropy(y_right)
                
            child_entropy = (len(y_left) / n_samples) * left_entropy + \
                            (len(y_right) / n_samples) * right_entropy

            info_gain = base_entropy - child_entropy

            if info_gain > best_info_gain:
                best_feature_index = feature_idx
                best_threshold = threshold
                best_info_gain = info_gain

    if best_info_gain < 0:
        best_info_gain = 0.0
        
    return (best_feature_index, best_threshold, best_info_gain)