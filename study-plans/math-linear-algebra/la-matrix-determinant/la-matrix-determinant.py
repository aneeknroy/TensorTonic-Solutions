import numpy as np

def matrix_determinant(A: list) -> float:
    """
    Returns the determinant as a Python float.
    """

    newArr = np.array(A)

    return np.linalg.det(newArr)