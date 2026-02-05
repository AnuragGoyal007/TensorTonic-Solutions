import numpy as np

def percentiles(x, q):
    """
    Compute percentiles using linear interpolation.
    """
    x = np.asarray(x)
    q = np.asarray(q)

    x_sorted = np.sort(x)
    n = len(x_sorted)

    pos = (q/100) * (n-1)

    lower = np.floor(pos).astype(int)
    upper = np.ceil(pos).astype(int)

    weights = pos - lower

    result = (1-weights) * x_sorted[lower] + weights * x_sorted[upper]

    return result