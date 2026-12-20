import numpy as np

def calculate_contrast(img) -> int:
    """
    Calculate the contrast of a grayscale image.
    Args:
        img (numpy.ndarray): 2D array representing a grayscale image with pixel values between 0 and 255.
    """
    if len(img) == 0 or len(img[0]) == 0:
        return -1

    rows = len(img)
    cols = len(img[0])

    max_val = -1
    min_val = 256

    for row in img:
        if len(row) != cols:
            return -1

        for pixel in row:
            if pixel > max_val:
                max_val = pixel
            if pixel < min_val:
                min_val = pixel

    return max_val - min_val