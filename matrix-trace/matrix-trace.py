import numpy as np

def matrix_trace(A: list) -> float:
    """
    Returns the trace as a float.
    """
    # Write code here
    fin = 0
    for j in range(len(A)):
        temp = A[j]
        tempTwo = temp[j]
        fin += tempTwo

    return fin