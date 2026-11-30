import numpy as np
def train_neuron(features: np.ndarray, labels: np.ndarray, initial_weights: np.ndarray, initial_bias: float, learning_rate: float, epochs: int) -> (np.ndarray, float, list[float]):
    # Your code here
    X = np.array(features, dtype=float)
    y = np.array(labels, dtype=float)
    w = np.array(initial_weights, dtype=float)
    b = float(initial_bias)
    mse_values = []
    for _ in range(epochs):
        z = X @ w + b 
        y_pred = 1/(1 + np.exp(-z))
        mse = np.mean((y_pred - y)**2)
        mse_values.append(mse)
        delta = (2/len(y))*(y_pred-y)*(y_pred*(1-y_pred))
        dw = X.T @ delta
        db = np.sum(delta)
        w -= learning_rate * dw
        b -= learning_rate * db
    updated_weights = np.round(w,4)
    updated_bias = np.round(b,4)
    mse_values = np.round(mse_values,4)
    return updated_weights, updated_bias, mse_values