def all_scores(movies, tastes):
    
            return (movies @ tastes)
        
# 'movies' her filmin tür oranlarını (satır), 'tastes' ise her izleyicinin tür zevkini (sütun) temsil eder.
# Fonksiyon, matris çarpımı (@) kullanarak her film ile her izleyici için tür değerlerini çarpar, toplar ve tüm puan tablosunu döndürür.

# In this problem, 'movies' represents each movie's genre weights (rows), and 'tastes' represents each viewer's genre preferences (columns).
# The required function uses matrix multiplication (@) to multiply and sum these values for every pair, returning the full table of enjoyment scores.        