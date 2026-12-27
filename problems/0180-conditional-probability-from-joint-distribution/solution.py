def conditional_probability(joint_distribution: dict) -> float:
    """
    Compute conditional probability P(A|B) from a joint probability distribution.

    Args:
        joint_distribution (dict): dictionary with keys ('A','B'), ('A','`B'), ('`A','B'), ('`A','`B')

    Returns:
        float: Conditional probability P(A|B)
    """
    # Your code here
    prob_b = joint_distribution[('A','B')] + joint_distribution[('`A','B')]
    if joint_distribution[('A','B')] == 0.0:
        return 0.0
    return round(joint_distribution[('A','B')]/prob_b, 4 )
