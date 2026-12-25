import numpy as np

def posterior(X, y, m0, S0, sigma2):
    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=float).reshape(-1)
    m0 = np.asarray(m0, dtype=float).reshape(-1)
    S0 = np.asarray(S0, dtype=float)

    S0_inv = np.linalg.inv(S0)
    SN_inv = S0_inv + (1.0 / sigma2) * (X.T @ X)
    SN = np.linalg.inv(SN_inv)
    rhs = S0_inv @ m0 + (1.0 / sigma2) * (X.T @ y)
    mN = np.linalg.solve(SN_inv, rhs)
    return mN, SN

def sequential_posterior(X, y, m0, S0, sigma2):
    # return (mN, SN, means)
    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=float).reshape(-1)
    m_curr = np.asarray(m0, dtype=float).copy()
    S_curr = np.asarray(S0, dtype=float).copy()

    N, D = X.shape
    means = np.zeros((N, D), dtype=float)
    for n in range(N):
        m_curr, S_curr = posterior(X[n : n + 1], y[n : n + 1], m_curr, S_curr, sigma2)
        means[n] = m_curr
    return m_curr, S_curr, means

def predictive(X_test, mN, SN, sigma2):
    # return (mean, var)
    X_test = np.asarray(X_test, dtype=float)
    mN = np.asarray(mN, dtype=float).reshape(-1)
    SN = np.asarray(SN, dtype=float)

    mean = X_test @ mN
    var = sigma2 + np.einsum("nd,de,ne->n", X_test, SN, X_test)
    return mean, var