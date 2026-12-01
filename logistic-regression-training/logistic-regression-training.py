import numpy as np

def _sigmoid(z: np.ndarray) -> np.ndarray:
    """
    Returns elementwise sigmoid values.
    """
    return np.where(z >= 0, 1/(1+np.exp(-z)), np.exp(z)/(1+np.exp(z)))

def train_logistic_regression(X: np.ndarray, y: np.ndarray, lr: float = 0.1, steps: int = 1000) -> tuple[np.ndarray, float]:
    w=np.zeros(X.shape[1])
    b=0.0
    m=X.shape[0]
    for i in range(steps):
        comb=np.dot(X,w)
        z=np.add(comb,b)
        act=_sigmoid(z)
        error = act - y
        dw = np.dot(X.T, error) / m
        db = np.sum(error) / m

        w -= lr * dw
        b -= lr * db

    return w, b

    