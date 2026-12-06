def best_slope(xs, ys):
    # xs, ys: the points, point i is (xs[i], ys[i])
    # return the slope of the line y = slope * x that fits them best
    
    pay = 0
    payda = 0

    for i in range(len(xs)):
        pay += xs[i]*ys[i]
        payda += xs[i] ** 2

    return pay/payda

# 'xs' ve 'ys', koordinat düzlemindeki noktaların x ve y değerlerini temsil eder (i. nokta: (xs[i], ys[i])).
# Fonksiyon, orijinden geçen y = slope * x doğrusunun bu noktalara en iyi oturmasını sağlayan
# eğim (slope) değerini en küçük kareler yöntemiyle hesaplar ve döndürür.

# In this problem, 'xs' and 'ys' represent the x and y coordinates of the points (point i is (xs[i], ys[i])).
# The function calculates and returns the slope of the line y = slope * x through the origin
# that best fits these points using the Ordinary Least Squares method.