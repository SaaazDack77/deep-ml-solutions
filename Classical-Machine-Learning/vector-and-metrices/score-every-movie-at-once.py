def scores(movies, taste):
    
    return (movies * taste).sum(axis=1)

# 'movies' katalogdaki tüm filmlerin tür oranlarını tutan bir tabloyu, 'taste' ise izleyicinin tür zevkini temsil eder.
# Fonksiyon, matris çarpımı kullanarak her film için tür değerleriyle izleyici zevkini çarpar ve her filmin kendi toplam keyif puanını ayrı ayrı döndürür.

# In this problem, 'movies' is a table representing the genre ratios of all movies in the catalog, and 'taste' is the viewer's preference rating for each genre.
# The required function uses matrix multiplication to multiply each movie's genre values by the viewer's preferences, returning an individual enjoyment score for every movie at once.