from sklearn.linear_model import Ridge
import numpy as np

class ModeloRidge:
    def __init__(self, alpha=1.0):
        """
        Regressão Ridge (L2 Regularization).
        Args:
            alpha: Parâmetro de regularização.
        """
        self.modelo = Ridge(alpha=alpha)
        
    def treinar(self, X, y):
        self.modelo.fit(X, y)
        
    def prever(self, X_novo):
        return self.modelo.predict(X_novo)

if __name__ == "__main__":
    ridge = ModeloRidge(alpha=0.5)
    X = [[0, 0], [0, 0], [1, 1]]
    y = [0, .1, 1]
    ridge.treinar(X, y)
    print(ridge.prever([[0.5, 0.5]]))
