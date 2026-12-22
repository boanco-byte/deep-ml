import numpy as np

def rgb_to_grayscale(image):
    """
    Convert an RGB image to grayscale using luminosity method.
    
    Args:
        image: RGB image as list or numpy array of shape (H, W, 3)
               with values in range [0, 255]
    
    Returns:
        Grayscale image as 2D list with integer values,
        or -1 if input is invalid
    """
    arr = np.array(image)

    if arr.ndim != 3 or arr.size == 0 or arr.shape[2] != 3 or np.min(arr) < 0 or np.max(arr) > 255:
        return -1

    grayscale = np.dot(arr, [0.299, 0.587, 0.114])
    return np.round(grayscale).astype(int).tolist()