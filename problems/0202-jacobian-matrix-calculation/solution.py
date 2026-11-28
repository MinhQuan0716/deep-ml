import numpy as np

def jacobian_matrix(f, x: list[float], h: float = 1e-5) -> list[list[float]]:
    """
    Compute the Jacobian matrix using numerical differentiation.
    
    Args:
        f: Function that takes a list and returns a list
        x: Point at which to evaluate the Jacobian
        h: Step size for finite differences
    
    Returns:
        Jacobian matrix as list of lists
    """
    # Your code here
    f0 = f(list(x))
    m = len(f0)
    n = len(x)
    J = [[0.0] * n for _ in range(m)]
    for j in range(n):
        x_plus = list(x)
        x_plus[j] += h
        x_minus = list(x)
        x_minus[j] -= h 
        f_plus = f(x_plus)
        f_minus = f(x_minus)
        for i in range(m):
         J[i][j] = float((f_plus[i]- f_minus[i])/(2*h))
    return J