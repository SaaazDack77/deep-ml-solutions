def fit_score(actual, predicted):
    # actual, predicted: one number per day
    # return 1 for perfect, 0 for no better than always guessing the average
    
    actual_avrg=(sum(actual)/len(actual)) 
    error_pile = 0

    for a, p in zip(actual, predicted):

        error_pile += (a-p)**2

    lazy_error_pile = 0
    
    for a in actual:
        
        lazy_error_pile += (a - actual_avrg) ** 2
    
    return 1 - (error_pile / lazy_error_pile)

# Bu fonksiyon, gerçek satışlarla model tahminleri arasındaki karesel hataları ortalamaya göre kıyaslayarak 1 (mükemmel) ile 0 veya altı arasında bir R² uyum skoru döndürür.
# This function compares squared forecast errors against a mean baseline to return an R² fit score (1 is perfect, 0 is no better than the average).
