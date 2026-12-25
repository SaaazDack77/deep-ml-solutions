import numpy as np

def rescale(known, listings):
    # known: the houses on the books, one row each: [price, rooms, km to the station] (a numpy array)
    # listings: this week's new listings, the same three columns (a numpy array)
    # return known, listings: both tables, rescaled so every column counts fairly
    
    mean = known.mean(axis=0)
    std = known.std(axis=0)  
    rescaled_know= ((known - mean) / std) 
    rescaled_listing = ((listings - mean) / std)

    return rescaled_know , rescaled_listing

# Bu fonksiyon, bilinen evlerin ortalaması ve standart sapmasını kullanarak tüm sütunları aynı ölçeğe getirir ve iki tabloyu da adil karşılaştırma için yeniden ölçeklendirilmiş olarak döndürür.
# This function scales all columns to a common unit using the mean and standard deviation of known houses, returning both tables rescaled for fair comparison