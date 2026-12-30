import numpy as np

def gaussian_mle(data: np.ndarray) -> tuple:
    """
    Compute Maximum Likelihood Estimates for Gaussian distribution parameters.
    
    Args:
        data: 1D numpy array of observations
        
    Returns:
        Tuple of (mean_mle, variance_mle)
    """
    
    mean_mle = np.mean(data)

    var_mle = np.mean((data - mean_mle) ** 2)

    return (float(mean_mle), float(var_mle))

# Bu fonksiyon, verilen veri dizisi için Maksimum Olabilirlik Tahmini (MLE) yöntemini kullanarak Gaussian dağılımının ortalama ve varyans parametrelerini hesaplar.
# This function computes the mean and variance parameters of a Gaussian distribution from a given data array using Maximum Likelihood Estimation (MLE).