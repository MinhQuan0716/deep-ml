import math
def cross_entropy_derivative(logits: list[float], target: int) -> list[float]:
    """
    Compute the derivative of cross-entropy loss with respect to logits.
    
    Args:
        logits: Raw model outputs (before softmax)
        target: Index of the true class (0-indexed)
        
    Returns:
        Gradient vector where gradient[i] = dL/d(logits[i])
    """
    # Your code here
    exp_values = [math.exp(val) for val in logits]
    total = sum(exp_values)
    deri_q = [val/total for val in exp_values]
    deri_q[target] -= 1
    return deri_q
    pass