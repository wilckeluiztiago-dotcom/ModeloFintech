from sklearn.linear_model import Lasso

class ModeloLasso:
    def __init__(self, alpha=0.1):
        """
        Regressão Lasso (L1 Regularization).
        Útil para seleção de variáveis (zera coeficientes irrelevantes).
        Args:
            alpha: Parâmetro de regularização.
        """
        self.modelo = Lasso(alpha=alpha)
        
    def treinar(self, X, y):
        self.modelo.fit(X, y)
        
    def prever(self, X_novo):
        return self.modelo.predict(X_novo)
    
    def coeficientes(self):
        return self.modelo.coef_

if __name__ == "__main__":
    lasso = ModeloLasso(alpha=0.1)
    # Exemplo onde a segunda feature é inútil
    X = [[0, 100], [1, 100], [2, 100]] 
    y = [0, 1, 2] # y = x1 + 0*x2
    lasso.treinar(X, y)
    print(f"Coeficientes: {lasso.coeficientes()}")
