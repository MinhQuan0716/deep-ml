import numpy as np

def random_split(data: np.ndarray, train_frac: float, validation_frac: float, seed: int = 123) -> list:
    """
    Randomly split a dataset into train, validation, and test subsets.
    """
    # Your code here
    n = data.shape[0]
    train_end = int( n * train_frac)
    validation_end = train_end + int( n * validation_frac)
    shuffle = np.random.default_rng(seed).permutation(n)
    data = data[shuffle]
    train_shuffle = data[:train_end]
    vali_shuff  = data[train_end:validation_end]
    test_shuffle = data[validation_end:]
    return[train_shuffle,vali_shuff,test_shuffle]