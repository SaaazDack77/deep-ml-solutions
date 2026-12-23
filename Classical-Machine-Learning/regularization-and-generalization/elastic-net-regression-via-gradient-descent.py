import numpy as np

def elastic_net_gradient_descent(
    X: np.ndarray,
    y: np.ndarray,
    alpha1: float = 0.1,
    alpha2: float = 0.1,
    learning_rate: float = 0.01,
    max_iter: int = 1000,
    tol: float = 1e-4,
) -> tuple:
    # Implement Elastic Net regression here

    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=float)

    n_samples, n_features = X.shape
    
    b = 0
    
    w = np.zeros(n_features, dtype=float)

    for _ in range(max_iter):

        e = X @ w + b - y
        grad_w = (X.T @ e) / n_samples + alpha1 * np.sign(w) + 2.0 * alpha2 * w
        grad_b = np.mean(e)

        w = w - learning_rate * grad_w
        b = float(b - learning_rate * grad_b)

        if np.sum(np.abs(grad_w)) < tol:
            break
    
    return w, b
# Bu fonksiyon, tahmin hatalarını adım adım azaltırken L1 ve L2 ceza payları ekleyerek hem gereksiz özellikleri eler hem de modelin ezber yapmasını (overfitting) önler.
# This function iteratively minimizes prediction errors while adding L1 and L2 penalty terms to eliminate irrelevant features and prevent overfitting.
