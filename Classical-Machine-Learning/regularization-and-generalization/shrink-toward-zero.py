def careful_slope(xs, ys, caution):
    # xs, ys: the points, point i is (xs[i], ys[i])
    # caution >= 0: how much to distrust a slope built on little evidence
    # return the slope of the line y = slope * x
    
    Numerator = sum(x * y for x, y in zip(xs, ys))

    Denominator = sum(x**2 for x in xs) + caution 

    if Denominator == 0:
         return 0.0
    
    return Numerator / Denominator

# Bu fonksiyon, eldeki verilerle orijinden geçen bir doğrunun eğimini hesaplar ve az veriye dayalı aşırı tahminleri engellemek için temkin (caution) payı ekler.
# This function calculates the slope of a line passing through the origin and adds a caution term to prevent extreme estimates based on little evidence.