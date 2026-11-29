import math
def activation_derivatives(x: float) -> dict[str, float]:
    """
    Compute the derivatives of Sigmoid, Tanh, and ReLU at a given point x.
    
    Args:
        x: Input value
        
    Returns:
        Dictionary with keys 'sigmoid', 'tanh', 'relu' and their derivative values
    """
    # Your code here
    sigmoid_deri = float((1/(1 + math.e**x))*(1-(1/(1+ math.e**x))))
    tanh_deri = float(1 - math.tanh(x)**2)
    relu_deri = 0.0
    if x > 0:
       relu_deri = 1.0
    else:
        relu_deri = 0.0
    dict = {
        "sigmoid": sigmoid_deri,
        "tanh": tanh_deri,
        "relu": relu_deri
    }
    return dict
    pass