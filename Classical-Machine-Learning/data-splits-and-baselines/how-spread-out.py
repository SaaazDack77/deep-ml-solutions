def spread(values):
    # values: a list of numbers
    # return how spread out they are (0 if all the same)
    
    average = sum(v for v in values) /len(values)
    standard = 0
    for v in values:

        standard +=(average - v)**2
    
    return (standard / len(values))**0.5

# Bu fonksiyon, değerlerin standart sapmasını hesaplayarak listenin ne kadar yayılmış olduğunu gösteren tek bir sayı döndürür.
# This function calculates the standard deviation of values and returns a single number representing how spread out the list is.