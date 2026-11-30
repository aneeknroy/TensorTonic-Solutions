import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here

    rows = len(A)
    columns = len(A[0])

    # setup dummy array
    fin = np.zeros((columns, rows), dtype=float)

    for i in range(len(A)):
        print(A[i])
        for j in range(len(A[i])):
            fin[j,i] = A[i][j]

    return fin

            