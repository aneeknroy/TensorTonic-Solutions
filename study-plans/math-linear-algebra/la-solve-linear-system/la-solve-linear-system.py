import numpy as np

def solve_linear_system(A: list, b: list) -> np.ndarray:
    """
    Returns the float64 solution vector.
    """
    a = np.array(A)
    B = np.array(b)

    return np.linalg.solve(a,B)