import numpy as np
def linear_regression_normal_equation(X: list[list[float]], y: list[float]) -> list[float]:
    # Your code here, make sure to round

    X = np.array(X)
    y = np.array(y)
    
    X_T = X.T
    
    X_T_X = X_T @ X
    
    X_T_X_inv = np.linalg.inv(X_T_X)
    
    X_T_y = X_T @ y
    
    theta = np.round(X_T_X_inv @ X_T_y, 4).tolist()

    return theta

# 'X' ve 'y', düzlemdeki veri noktalarının konumlarını ve hedef değerlerini temsil eder ('X' girdileri, 'y' ise gerçek sonuçları tutar).
# Fonksiyon, bu noktaların tam ortasından geçerek aralarındaki hata payını en aza indiren en uygun düz çizginin eğimini ve başlangıç noktasını
# Normal Denklem (Normal Equation) yöntemiyle tek adımda hesaplar ve 4 ondalık basamağa yuvarlanmış katsayılar listesi olarak döndürür.

# 'X' and 'y' represent the input features and target values of data points scattered on a plane.
# The function calculates and returns the slope and intercept of the straight line that cuts closest through all points (minimizing total error)
# in a single step using the Normal Equation, rounded to four decimal places.
