import numpy as np

def numerical_gradient_check(f, x, analytical_grad, epsilon=1e-7):
    """
    Perform numerical gradient checking using centered finite differences.
    
    Args:
        f: A function that takes a array and returns a scalar
        x: numpy array, the point at which to check gradient
        analytical_grad: numpy array, the analytically computed gradient
        epsilon: float, small value for finite difference approximation
    
    Returns:
        tuple: (numerical_grad, relative_error)
    """
    x = np.array(x, dtype=float)
    analytical_grad = np.array(analytical_grad, dtype=float)
    numerical_grad = np.zeros_like(x)
    
    it = np.nditer(x, flags=['multi_index'], op_flags=['readwrite'])
    while not it.finished:
        idx = it.multi_index
        original_val = x[idx]
        
        
        x[idx] = original_val + epsilon
        f_plus = f(x)
        
        
        x[idx] = original_val - epsilon
        f_minus = f(x)
        
        
        numerical_grad[idx] = (f_plus - f_minus) / (2 * epsilon)
        
       
        x[idx] = original_val
        it.iternext()
        
    
    numerator = np.linalg.norm(numerical_grad - analytical_grad)
    denominator = np.linalg.norm(numerical_grad) + np.linalg.norm(analytical_grad)
    
    
    if denominator == 0:
        relative_error = 0.0
    else:
        relative_error = numerator / denominator
        
    return numerical_grad, float(relative_error)

# 'f', 'x' ve 'analytical_grad'; sırasıyla test edilecek amaç fonksiyonunu, türevin hesaplanacağı noktayı ve analitik olarak bulunan gradyan vektörünü temsil eder.
# Fonksiyon, 'x' noktasının her bir boyutunda çok küçük adımlar (epsilon) atarak Merkezi Sonlu Farklar yöntemiyle gerçek sayısal gradyanı hesaplar,
# ardından bu sonucu analitik gradyan ile kıyaslayarak sayısal gradyan dizisini ve aralarındaki bağıl hatayı (relative error) döndürür.

# 'f', 'x', and 'analytical_grad' represent the scalar objective function, the evaluation point, and the analytically computed gradient vector, respectively.
# The function approximates the true numerical gradient using the centered finite difference method by perturbing each dimension of 'x' by a small epsilon,
# and returns a tuple containing the numerical gradient array and the normalized relative error compared to the analytical gradient.