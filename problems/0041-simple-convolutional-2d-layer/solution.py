import numpy as np

def simple_conv2d(input_matrix: np.ndarray, kernel: np.ndarray, padding: int, stride: int):
    input_height, input_width = input_matrix.shape
    kernel_height, kernel_width = kernel.shape

    output_height = int((input_height + 2 * padding - kernel_height) / stride + 1)
    output_width = int((input_width + 2 * padding - kernel_width) / stride + 1)

    output_matrix = np.empty((output_height, output_width))

    for i in range(-padding, input_height + padding - kernel_height + 1, stride):
        for j in range(-padding, input_width + padding - kernel_width + 1, stride):
            total = 0.0
            for h in range(kernel_height):
                for w in range(kernel_width):
                    x = i + h
                    y = j + w

                    if x >= 0 and x < input_height and y >= 0 and y < input_width:
                        total += input_matrix[x][y] * kernel[h][w]
            output_x = (i + padding) // stride
            output_y = (j + padding) // stride

            output_matrix[output_x][output_y] = total
    
    return output_matrix
