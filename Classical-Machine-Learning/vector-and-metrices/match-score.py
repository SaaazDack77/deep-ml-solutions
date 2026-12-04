def match(taste, movie):
    
    
    return sum(taste * movie for taste, movie in zip(taste , movie))

# 'taste' izleyicinin tür zevkini, 'movie' filmin tür oranlarını temsil eder.
# Fonksiyon, her tür için bu iki değeri çarpar ve sonuçları toplayarak toplam keyif puanını döndürür.

# In this problem, 'taste' is the viewer's preference rating, and 'movie' is the movie's score.
# The required function multiplies the viewer's rating by the movie's score and sums these products for all items.
    