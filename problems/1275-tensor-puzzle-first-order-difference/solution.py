import numpy as np

def diff(a: np.ndarray) -> np.ndarray:
    """out[0]=a[0]; out[i]=a[i]-a[i-1] for i>0."""
    # Your code here
    out = np.arange(len(a))
    for i in range(len(a)):
        if i >=  1:
            out[i] = a[i] - a[i-1]
        else:
            out[i] = a[i]
    return out
