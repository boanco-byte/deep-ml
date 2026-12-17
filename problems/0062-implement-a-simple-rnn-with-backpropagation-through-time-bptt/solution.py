
import numpy as np
class SimpleRNN:
    def __init__(self, input_size, hidden_size, output_size):
        """
        Initializes the RNN with random weights and zero biases.
        """
        self.hidden_size = hidden_size
        self.W_xh = np.random.randn(hidden_size, input_size)*0.01
        self.W_hh = np.random.randn(hidden_size, hidden_size)*0.01
        self.W_hy = np.random.randn(output_size, hidden_size)*0.01
        self.b_h = np.zeros((hidden_size, 1))
        self.b_y = np.zeros((output_size, 1))
        
        self.cache = []

    def forward(self, x):
        """
        Forward pass through the RNN for a given sequence of inputs.
        """
        self.cache = []
        self.outputs = []
        h = np.zeros((self.hidden_size, 1), dtype=np.float32)
    
        for x_i in x:
            x_i = np.array(x_i, dtype=np.float32).reshape(-1, 1)

            h_prev = h
        
            h = np.tanh(self.W_xh @ x_i + self.W_hh @ h_prev + self.b_h)
            y = self.W_hy @ h + self.b_y
        
            self.cache.append((h_prev, h))
            self.outputs.append(y)
        
        return np.array(self.outputs)
              

    def backward(self, x, y, learning_rate):
        """
        Backpropagation through time to adjust weights based on error gradient.
        """
        dW_xh = np.zeros_like(self.W_xh)
        dW_hh = np.zeros_like(self.W_hh)
        dW_hy = np.zeros_like(self.W_hy)
        db_h  = np.zeros_like(self.b_h)
        db_y  = np.zeros_like(self.b_y)
        
        dh_next = np.zeros((self.hidden_size, 1), dtype=np.float32)
        
        for x_i, (h_prev, h), y_pred, y_true in zip(x[::-1], self.cache[::-1], self.outputs[::-1], y[::-1]):
            x_i = np.array(x_i, dtype=np.float32).reshape(-1, 1)
            y_true = np.array(y_true, dtype=np.float32).reshape(-1, 1)
            
            dL_dy = y_pred - y_true
            dW_hy += dL_dy @ h.T
            db_y += dL_dy
            
            dL_dh = self.W_hy.T @ dL_dy + dh_next
            dh_raw = dL_dh * (1 - h ** 2)
            dW_xh += dh_raw @ x_i.T
            dW_hh += dh_raw @ h_prev.T
            db_h += dh_raw

            dh_next = self.W_hh.T @ dh_raw
            
        self.W_xh -= learning_rate * dW_xh
        self.W_hh -= learning_rate * dW_hh
        self.W_hy -= learning_rate * dW_hy
        self.b_h -= learning_rate * db_h
        self.b_y -= learning_rate * db_y