import numpy as np

def standard_scaler(X_train: np.ndarray, X_test: np.ndarray) -> np.ndarray:
    """
    Fit a standard scaler on X_train and transform X_test.
    Returns the standardized X_test as a numpy array.
    """
    X_train = np.asarray(X_train, dtype=float)
    X_test = np.asarray(X_test, dtype=float)

    mean = np.mean(X_train, axis=0)
    std = np.std(X_train, axis=0)

    std = np.where(std == 0, 1.0, std)

    return ((X_test - mean) / std)

# Bu fonksiyon, eğitim setinden (X_train) her özellik için ortalama ve standart sapmayı öğrenir, sıfıra bölme hatalarını önler ve bu istatistikleri kullanarak test setini (X_test) standardize edip döndürür.
# This function learns the per-feature mean and standard deviation from the training set (X_train), prevents division-by-zero errors, and uses these statistics to standardize and return the test set (X_test).
