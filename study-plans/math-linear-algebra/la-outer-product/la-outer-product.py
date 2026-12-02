import numpy as np

def outer_product(u: list, v: list) -> np.ndarray:
    """
    Returns the float64 outer-product matrix.
    """

    fin = []

    for j in u:
        temp = []
        for i in v:
            temp.append(j*i)
        print(temp)
        fin.append(temp)

    return fin