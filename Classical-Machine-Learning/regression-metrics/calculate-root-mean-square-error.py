import numpy as np

def rmse(y_true, y_pred):
    # Write your code here

    if y_true.shape != y_pred.shape or y_true.size == 0:
    
       raise ValueError("Arrays must have the same shape and non zero size.")
    
    error =y_true - y_pred

    sqr = (error)**2

    mse = np.mean(sqr)

    rmse_res = np.sqrt(mse)
    
    return round(rmse_res,3)

# Bu fonksiyon, gerçek değerler ile model tahminleri arasındaki farkların karelerinin ortalamasının karekökünü alarak hatayı orijinal biriminde ölçen ve 0'a yaklaştıkça mükemmelleşen RMSE değerini döndürür.
# This function calculates the square root of the average squared differences between actual values and model predictions, returning the RMSE in the original units where values closer to 0 indicate a better fit.
