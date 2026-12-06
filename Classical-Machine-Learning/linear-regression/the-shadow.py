def shadow(arrow, direction):
    # arrow, direction: [across, up], e.g. [3, 4] and [1, 0]
    # return how far the arrow's shadow reaches along the direction
    # (negative if it falls backward)

    dot_product = arrow[0] * direction[0] + arrow[1] * direction[1]
    direction = (direction[0]**2+direction[1]**2)**0.5
    
    return dot_product / direction

# 'arrow' ve 'direction', düzlemdeki iki okun [yatay, dikey] koordinatlarını temsil eder.
# Fonksiyon, 'arrow' okunun 'direction' yönü üzerine dik açıyla düşen gölgesinin uzunluğunu
# skaler izdüşüm yöntemiyle hesaplar ve döndürür (gölge ters yöne düşerse sonuç negatif olur).

# In this problem, 'arrow' and 'direction' represent the [across, up] coordinates of two vectors on a flat floor.
# The function calculates and returns how far the arrow's shadow reaches along the direction
# using scalar projection (returning a negative value if the shadow falls backward).