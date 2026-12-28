import numpy as np

def outer(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Outer product of 1-D arrays a and b via broadcasting."""
    # Your code here
    a = a[:,np.newaxis]
    b = b[np.newaxis,:]
    return a*b
