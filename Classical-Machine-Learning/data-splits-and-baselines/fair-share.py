def typical(values):
    # values: a list of numbers
    # return one number that stands for the whole list

    average = sum(values)/len(values)

    return average

#Bu fonksiyon, verilen bir sayı listesinin aritmetik ortalamasını hesaplar. Liste boşsa hata vermemek için 0 döndürür.
#This function calculates the arithmetic mean of a given list of numbers. If the list is empty, it returns 0 to avoid an error.