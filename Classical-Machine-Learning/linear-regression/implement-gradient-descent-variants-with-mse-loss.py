# import numpy as np

def gradient_descent(X, y, weights, learning_rate, n_epochs, batch_size=1, method='batch'):
    """
    Perform gradient descent optimization.
    
    Args:
        X: Feature matrix of shape (m, n)
        y: Target values of shape (m,)
        weights: Initial weights of shape (n,)
        learning_rate: Step size for gradient descent
        n_epochs: Number of complete passes through the dataset
        batch_size: Size of batches for mini-batch gradient descent (default: 1)
        method: Type of gradient descent ('batch', 'stochastic', or 'mini_batch')
    
    Returns:
        Optimized weights
    """
    w = weights.copy().astype(float)
    m = len(X)
    
    
    for _ in range(n_epochs):
        
        
        if method == 'batch':
            gradient = (2 / m) * X.T.dot(X.dot(w) - y)
            w -= learning_rate * gradient
            
        
        elif method == 'stochastic':
            for i in range(m):
                X_i = X[i:i+1]
                y_i = y[i:i+1]
                gradient = 2 * X_i.T.dot(X_i.dot(w) - y_i)
                w -= learning_rate * gradient
                
        
        elif method == 'mini_batch':
            for i in range(0, m, batch_size):
                X_b = X[i:i + batch_size]
                y_b = y[i:i + batch_size]
                k = len(X_b)
                gradient = (2 / k) * X_b.T.dot(X_b.dot(w) - y_b)
                w -= learning_rate * gradient
                
    return w

# 'X' ve 'y', düzlemdeki veri noktalarının özelliklerini ve hedef değerlerini temsil eder ('X' girdileri, 'y' ise gerçek sonuçları tutar).
# Fonksiyon, bu noktalara en az hatayla uyum sağlayan en iyi çizginin ağırlıklarını ('weights'), seçilen Gradyan İnişi (Gradient Descent) varyantına göre
# ('batch', 'stochastic' veya 'mini_batch') adım adım güncelleyerek hesaplar ve optimize edilmiş ağırlıkları dizi olarak döndürür.

# 'X' and 'y' represent the input features and target values of data points scattered on a plane.
# The function iteratively updates and returns the optimal weights that fit the points with minimum error,