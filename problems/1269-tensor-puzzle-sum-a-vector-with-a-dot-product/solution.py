import numpy as np

def vector_sum(a: np.ndarray):
    """Sum elements of 1-D array a without np.sum / loops."""
    # Your code here
    nums = np.arange(len(a))
    ones = nums >= 0
    res = a @ ones
    return res
