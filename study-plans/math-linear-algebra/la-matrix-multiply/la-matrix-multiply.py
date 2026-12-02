import numpy as np

def matrix_multiply(A: list, B: list) -> np.ndarray:
    """
    Returns the matrix product as a float64 array.
    """
    a, b = np.array(A), np.array(B)

    return np.matmul(a, b, dtype=np.float64)