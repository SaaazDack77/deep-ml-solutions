import numpy as np

def r_squared(y_true, y_pred):
    # Write your code here
    
    avrg = np.mean(y_true)

    res = np.sum((y_true - y_pred)**2)

    tot = np.sum((y_true - avrg)**2)

    return 1 - (res / tot)

# Bu fonksiyon, gerçek değerlerle model tahminleri arasındaki karesel hataları ortalamaya göre kıyaslayarak 1 (mükemmel) ile 0 veya altı arasında bir R² uyum skoru döndürür.
# This function compares squared prediction errors against a mean baseline to return an R² fit score (1 is perfect, 0 is no better than the average).terminal.integrated.shellIntegration.enabled