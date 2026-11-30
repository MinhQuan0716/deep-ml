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
    q = [val/total for val in exp_values]
    deri_q = [0.0 for _ in range(len(q))]
    for i in range(len(q)):
        deri_q[i] = q[i] - 0
        if target == 0:
            deri_q[0] = q[0] - 1
        elif target == 1:
            deri_q[1] = q[1] - 1
        else:
            deri_q[2] = q[2] - 1
    return deri_q
    pass