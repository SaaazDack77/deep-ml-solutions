def orthogonal_projection(v, L):
    """
    Compute the orthogonal projection of vector v onto line L.

    :param v: The vector to be projected
    :param L: The line vector defining the direction of projection
    :return: List representing the projection of v onto L
    """
    
    pay = sum(v_i * l_i for v_i, l_i in zip(v, L))
    payda = sum(l_i * l_i for l_i in L)

    skaler = pay / payda

    return [round(skaler * l_i, 3) for l_i in L]

# 'v' ve 'L', uzaydaki iki okun koordinatlarını temsil eder ('v' asıl ok, 'L' ise gölgenin düşeceği doğrultudur).
# Fonksiyon, 'v' okunun 'L' doğrultusu üzerine dik açıyla (90 derece) düşen gölgesini
# dik izdüşüm (orthogonal projection) yöntemiyle hesaplar ve 3 ondalık basamağa yuvarlanmış yeni bir vektör olarak döndürür.

# 'v' and 'L' represent the coordinates of two vectors ('v' is the original arrow, and 'L' defines the ground line).
# The function calculates and returns the exact coordinates of the arrow's shadow cast perpendicularly onto the line 'L'
# using orthogonal projection, rounded to three decimal places.
