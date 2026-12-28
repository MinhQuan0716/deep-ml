import numpy as np

def eye(n: int) -> np.ndarray:
    """n x n identity matrix without np.eye."""
    # Your code here
    if n < 0:
        return np.empty
    arr = np.arange(n * n).reshape(n,n)
    re_arr = (arr < 0).astype(float)
    idx = np.arange(len(re_arr))
    re_arr[idx,idx] = 1
    return re_arr
