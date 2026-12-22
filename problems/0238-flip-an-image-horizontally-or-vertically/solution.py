import numpy as np

def flip_image(image, direction):
    """
    Flip an image horizontally or vertically.
    
    Args:
        image: 2D or 3D list/array representing a grayscale or RGB image
        direction: string, either 'horizontal' or 'vertical'
    
    Returns:
        Flipped image as a nested list, or -1 if input is invalid
    """
    if direction not in ('horizontal', 'vertical'):
        return -1
        
    arr = np.array(image)
    
    if arr.size == 0 or arr.ndim not in (2, 3):
        return -1

    if direction == 'horizontal':
        return np.fliplr(arr).tolist()
    else:
        return np.flipud(arr).tolist()