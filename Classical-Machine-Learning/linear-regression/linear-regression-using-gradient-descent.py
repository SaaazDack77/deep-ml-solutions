#import numpy as np

#def linear_regression_gradient_descent(X: np.ndarray, y: np.ndarray, alpha: float, iterations: int) -> np.ndarray:
"""
    Perform linear regression using gradient descent.

    Args:
        X: Feature matrix of shape (m, n) where first column is all ones (for intercept)
        y: Target vector of shape (m,)
        alpha: Learning rate
        iterations: Number of gradient descent iterations
    
    Returns:
        Learned weights as a 1D array of shape (n,)
    """
   # m, n = X.shape
   # y = y.reshape(-1, 1)  # Ensure y is a column vector
   # theta = np.zeros((n, 1))  # Initialize weights to zeros

    # Your code here: implement gradient descent

   # for _ in range(iterations):
   #     predictions = X @ theta
   #     errors = predictions - y
   #     gradient = (1 / m) * (X.T @ errors)
   #     theta = theta - alpha * gradient

   # return theta.flatten()
   
# 'X' ve 'y', düzlemdeki veri noktalarının özelliklerini ve hedef değerlerini temsil eder ('X' girdileri, 'y' ise gerçek sonuçları tutar).
# Fonksiyon, sıfırdan başlayarak Gradyan İnişi (Gradient Descent) algoritmasıyla belirli iterasyon sayısı boyunca küçük adımlarla hatayı en aza indirir
# ve veri noktalarının ortasından geçen en uygun düz çizginin başlangıç noktası ile eğimini (öğrenilmiş ağırlıkları) 1 boyutlu dizi olarak döndürür.

# 'X' and 'y' represent the input features and target values of data points scattered on a plane.
# Starting from zeros, the function iteratively minimizes the prediction error using the Gradient Descent algorithm over a set number of steps,
# returning the learned intercept and slope (weights) of the best-fitting straight line as a 1D array.
 