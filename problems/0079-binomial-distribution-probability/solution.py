import math

def binomial_probability(n: int, k: int, p: float) -> float:
    """
    Calculate the probability of exactly k successes in n Bernoulli trials.
    
    Args:
        n: Total number of trials
        k: Number of successes
        p: Probability of success on each trial
    
    Returns:
        Probability of k successes
    """
    r = min(k, n - k)
    comb = 1
    for i in range(1, r + 1):
       comb = comb * (n - r + i) // i
    res = comb * p**k * (1 - p)**(n-k)
    return res