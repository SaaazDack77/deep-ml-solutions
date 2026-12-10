def average_growth(factors):
    # factors: one per year, e.g. [1.5, 0.5] is +50% then -50%
    # return one yearly factor that stands for all the years
    
    product =1

    for f in factors:

        product *= f 

    return product ** (1 / len(factors))

# Bu fonksiyon, verilen yıllık büyüme çarpanlarının geometrik ortalamasını alarak tüm yılları temsil eden tek bir yıllık çarpan döndürür.
# This function calculates the geometric mean of the given yearly growth factors and returns a single yearly factor representing all years.

