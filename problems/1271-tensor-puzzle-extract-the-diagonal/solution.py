import numpy as np

def diag(A: np.ndarray) -> np.ndarray:
    """Return the main diagonal of square matrix A."""
    # Your code here
    n = len(A)
    idx = np.arange(n)
    diag = A[idx,idx]
    return diag
