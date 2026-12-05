def area_change(matrix):
    # matrix: [[a, b], [c, d]]; the across arrow lands on [a, c],
    # the up arrow on [b, d]
    # return how many times areas get bigger (negative if flipped over)

    a = matrix[0][0]
    b = matrix[0][1]
    c = matrix[1][0]
    d = matrix[1][1]

    return a*d - c*b

# 'matrix', 2x2 boyutunda bir matrisi temsil eder.
# Fonksiyon, matrisin determinantını hesaplayarak alanın kaç kat değiştiğini döndürür.
# Sonucun negatif olması, şeklin ters çevrildiğini ifade eder.

# In this problem, 'matrix' represents a 2x2 matrix.
# The function calculates the determinant to determine how many times the area changes.
# A negative result indicates that the shape has been flipped.