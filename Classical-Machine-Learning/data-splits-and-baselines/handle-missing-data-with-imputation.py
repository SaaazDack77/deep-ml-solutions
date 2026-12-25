import numpy as np

def impute_missing_data(data: np.ndarray, strategy: str = 'mean') -> np.ndarray:
    """
    Impute missing values in a 2D array using the specified strategy.
    
    Args:
        data: 2D numpy array with missing values represented as np.nan
        strategy: Imputation strategy - 'mean', 'median', or 'mode'
        
    Returns:
        2D numpy array with missing values imputed
    """
    data_copy = np.array(data , float, copy=True)

    for i in range(len(data_copy[0])):

        sutun = data_copy[:, i]
        gecerli = sutun[~np.isnan(sutun)]

        if len(gecerli)==0:
            continue
        
        if strategy == 'mean':
            deger = np.mean(gecerli)
        
        elif strategy == 'median':
            deger = np.median(gecerli)

        elif strategy == 'mode':
            benzersizler, sayilar = np.unique(gecerli, return_counts=True)
            deger = benzersizler[np.argmax(sayilar)]

        sutun[np.isnan(sutun)] = deger

    return data_copy

# Bu fonksiyon, 2 boyutlu bir veri setindeki eksik (NaN) değerleri her sütunun kendi ortalaması, medyanı veya modu ile doldurarak temizlenmiş yeni bir dizi döndürür.
# This function fills missing (NaN) values in a 2D dataset using each column's own mean, median, or mode, and returns a new cleaned array.
