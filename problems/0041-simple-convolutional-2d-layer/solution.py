import numpy as np
from numpy.lib.stride_tricks import sliding_window_view

def simple_conv2d(input_matrix: np.ndarray, kernel: np.ndarray, padding: int, stride: int):
    # Bước 1: Thêm padding
    if padding > 0:
        padded_input = np.pad(input_matrix, pad_width=padding, mode='constant', constant_values=0)
    else:
        padded_input = input_matrix

    # Bước 2: Tạo toàn bộ các cửa sổ trượt (không tốn thêm RAM)
    # Shape trả về: (H_windows, W_windows, kernel_height, kernel_width)
    windows = sliding_window_view(padded_input, kernel.shape)

    # Bước 3: Lấy mẫu theo bước nhảy (stride)
    # Shape trả về: (output_height, output_width, kernel_height, kernel_width)
    strided_windows = windows[::stride, ::stride]

    # Bước 4: Nhân tích chập toàn bộ cùng lúc bằng einsum
    # 'ijkl,kl->ij': nhân 2 chiều cuối (kl) của windows với kernel (kl), sau đó cộng tổng lại
    output_matrix = np.einsum('ijkl,kl->ij', strided_windows, kernel)

    return output_matrix
