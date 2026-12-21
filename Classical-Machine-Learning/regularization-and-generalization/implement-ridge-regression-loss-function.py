import numpy as np

def ridge_loss(X: np.ndarray, w: np.ndarray, y_true: np.ndarray, alpha: float) -> float:
    # Your code here

    y_pred = X @ w
    
    mse = np.mean((y_true - y_pred) ** 2)
    
    l2_penalty = alpha * np.sum(w ** 2)

    return float(mse + l2_penalty)

# Bu fonksiyon, modelin tahmin hatalarını ölçer ve ağırlıkların aşırı büyüyerek ezberlemeye yol açmasını engellemek için temkin (ceza) payı ekler.
# This function measures the model's prediction errors and adds a caution (penalty) term to prevent weights from growing too large and causing overfitting.