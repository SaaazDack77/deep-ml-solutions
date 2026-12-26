def together(xs, ys):
    mean_x = sum(xs) / len(xs)
    mean_y = sum(ys) / len(ys)
    
    total = 0
    sum_sq_x = 0
    sum_sq_y = 0
    
    for x, y in zip(xs, ys):
        diff_x = x - mean_x
        diff_y = y - mean_y
        
        total += diff_x * diff_y
        sum_sq_x += diff_x ** 2
        sum_sq_y += diff_y ** 2
        
    denominator = (sum_sq_x * sum_sq_y) ** 0.5
    if denominator == 0:
        return 0
        
    return total / denominator

# Bu fonksiyon, iki veri listesi arasındaki doğrusal ilişkinin yönünü ve gücünü (Pearson korelasyon katsayısını) birimlerden bağımsız olarak hesaplar.
# This function calculates the direction and strength of the linear relationship (Pearson correlation coefficient) between two lists, independent of their units.