import math
def softmax_derivative(x: list[float]) -> list[list[float]]:
    """
    Compute the Jacobian matrix of the softmax function.
    
    Args:
        x: Input vector of real numbers
        
    Returns:
        Jacobian matrix J where J[i][j] = d(softmax_i)/d(x_j)
    """
    # Your code here
    n = len(x)
    exp_values = [math.exp(val) for val in x]
    total = sum(exp_values)
    s = [val / total for val in exp_values]
    J = [[0 for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if j == i:
               J[i][i] = s[i] * (1-s[i])
            else:
               J[i][j] = -s[i] * s[j]
    return J