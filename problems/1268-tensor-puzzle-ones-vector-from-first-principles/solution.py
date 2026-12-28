import numpy as np

def ones(n: int) -> np.ndarray:
    """Return a length-n float vector of ones without calling np.ones."""
    # Your code here
    nums = np.arange(n)
    ones = nums >= 0
    ones = ones.astype(int)
    return ones
    pass
