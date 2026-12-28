import numpy as np

def simulate_clt(distribution: str, n: int, runs: int = 10000, seed: int = 42) -> dict:
    """
    Simulate the Central Limit Theorem.

    Args:
        distribution (str): The distribution to sample from ('uniform', 'exponential', 'bernoulli').
        n (int): Sample size.
        runs (int): Number of repeated experiments.
        seed (int): Random seed for reproducibility.

    Returns:
        dict: {'mean': float, 'std': float} of the standardized sample means.
    """
    np.random.seed(seed)
    # Your implementation here
    match distribution:
        case 'uniform':
            sample = np.random.uniform(0,1,size = (runs, n))
            sample_mean = sample.mean(axis = -1)
            z_score  = (sample_mean - 0.5) / ((1/12)**(1/2) / np.sqrt(n))
            mean = np.mean(z_score)
            std = np.std(z_score)
            return {
                    "mean":mean,
                    "std": std
                }
        case 'exponential':
            sample = np.random.exponential(1.0,size = (runs,n))
            sample_mean = sample.mean(axis = -1)
            z_score  = (sample_mean - 1) / (1 / np.sqrt(n))
            mean = np.mean(z_score)
            std = np.std(z_score)
            return {
                    "mean":mean,
                    "std": std
                }
        case 'bernoulli':
            sample = (np.random.rand(runs, n) < 0.3).astype(float)
            sample_mean = sample.mean(axis = -1)
            z_score  = (sample_mean - 0.3) / ((0.3*0.7)**(1/2) / np.sqrt(n))
            mean = np.mean(z_score)
            std = np.std(z_score)
            return {
                    "mean":mean,
                    "std": std
               }
        case _:
            raise ValueError(f"Unsupported operation")