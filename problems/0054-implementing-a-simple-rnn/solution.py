import numpy as np

def rnn_forward(input_sequence: list[list[float]], initial_hidden_state: list[float], Wx: list[list[float]], Wh: list[list[float]], b: list[float]) -> list[float]:
    input_sequence = np.array(input_sequence, dtype=np.float32)
    h = np.array(initial_hidden_state, dtype=np.float32)
    Wx = np.array(Wx, dtype=np.float32)
    Wh = np.array(Wh, dtype=np.float32)
    b = np.array(b, dtype=np.float32)

    for x in input_sequence:
        input_term = Wx @ x
        hidden_term = Wh @ h
        pre_activation = input_term + hidden_term + b

        h = np.tanh(pre_activation)

    final_hidden_state = np.round(h, 4)
    
    return final_hidden_state