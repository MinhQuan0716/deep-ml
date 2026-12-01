import numpy as np

def numerical_gradient_check(f, x, analytical_grad, epsilon=1e-7):
    """
    Perform numerical gradient checking using centered finite differences.
    
    Args:
        f: A function that takes a numpy array and returns a scalar
        x: numpy array, the point at which to check gradient
        analytical_grad: numpy array, the analytically computed gradient
        epsilon: float, small value for finite difference approximation
    
    Returns:
        tuple: (numerical_grad, relative_error)
    """
    # Your code here
    x_arr = np.asarray(x, dtype = float)
    grad_arr = np.asarray(analytical_grad, dtype = float)
    numerical_grad = np.zeros_like(x_arr)
    for idx in np.ndindex(x_arr.shape):
        x_plus = x_arr.copy()
        x_plus[idx]+= epsilon
        x_minus = x_arr.copy()
        x_minus[idx]-= epsilon
        f_plus = f(x_plus)
        f_minus = f(x_minus)
        numerical_grad[idx] = (f_plus - f_minus) / (2 * epsilon)
    diff_norm = np.linalg.norm(numerical_grad - grad_arr)
    denom = np.linalg.norm(numerical_grad) + np.linalg.norm(grad_arr)
    relative_error = 0.0 if denom == 0 else float(diff_norm / denom)
    return (numerical_grad, relative_error)