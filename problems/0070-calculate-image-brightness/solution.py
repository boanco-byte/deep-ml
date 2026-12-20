
def calculate_brightness(img):
    if not img or not img[0]:
        return -1

    rows = len(img)
    cols = len(img[0])
    total = 0

    for row in img:
        if len(row) != cols:
            return -1

        for pixel in row:
            if not (0 <= pixel <= 255):
                return -1
            total += pixel

    return round(total / (rows * cols), 2)
