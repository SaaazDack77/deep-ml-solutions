def inverse_2x2(matrix: list[list[float]]) -> list[list[float]] | None:
    """
    Calculate the inverse of a 2x2 matrix.
    
    Args:
        matrix: A 2x2 matrix represented as [[a, b], [c, d]]
    
    Returns:
        The inverse matrix as a 2x2 list, or None if the matrix is singular
        (i.e., determinant equals zero)
    """

    a = matrix[0][0]
    b = matrix[0][1]
    c = matrix[1][0]
    d = matrix[1][1]

    det = a*d - c*b

    if det ==0:
        return None

    return [
        [d / det, -b / det],
        [-c / det, a / det]
    ]
    
# 'matrix', 2x2 boyutunda bir matrisi temsil eder.
# Fonksiyon, matrisin determinantını hesaplayarak ters matrisini (inverse) bulur.
# Determinant sıfır ise matrisin tersi olmadığı için None döndürür.

# In this problem, 'matrix' represents a 2x2 matrix.
# The function calculates the determinant to find the inverse of the matrix.
# If the determinant is zero, the matrix has no inverse, so it returns None.