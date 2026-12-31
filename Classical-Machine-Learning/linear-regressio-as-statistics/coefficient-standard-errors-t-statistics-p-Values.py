import math

import numpy as np


def ols_inference(X: np.ndarray, y: np.ndarray) -> tuple:
    """Least-squares fit with an intercept, plus inference on each coefficient.

    Args:
        X (np.ndarray): (n, p) design matrix without an intercept column.
        y (np.ndarray): (n,) target.

    Returns:
        tuple: (coef, se, t, p), each a length-(p+1) array, intercept first.
    """
    n, p = X.shape

    D = np.column_stack([np.ones(n), X])

    coef = np.linalg.lstsq(D, y, rcond=None)[0]
    y_pred = D @ coef
    
    residuals = y - y_pred
    rss = np.sum(residuals ** 2)
    sigma2 = rss / (n - p - 1)

    cov_matrix = sigma2 * np.linalg.inv(D.T @ D)
    variances = np.diag(cov_matrix)
    se = np.sqrt(variances)

    t = coef / se
    p = np.array([2 * (1 - 0.5 * (1 + math.erf(abs(val) / math.sqrt(2)))) for val in t])

    return (coef, se, t, p)

# Bu fonksiyon, çoklu doğrusal regresyon modelini sabit terimle (intercept) kurar ve her bir katsayı için tahmin değerini, standart hatayı, t-istatistiğini ve p-değerini hesaplar.
# This function fits an ordinary least squares (OLS) linear regression model with an intercept, and calculates the estimated coefficients, standard errors, t-statistics, and p-values for each predictor.
