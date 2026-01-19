from sklearn.linear_model import ElasticNet

class ModeloElasticNet:
    def __init__(self, alpha=1.0, l1_ratio=0.5):
        """
        ElasticNet (Combinação L1 e L2).
        Args:
            alpha: Peso total da penalidade (L1 + L2).
            l1_ratio: Taxa de mistura. 0 = Ridge, 1 = Lasso.
        """
        self.modelo = ElasticNet(alpha=alpha, l1_ratio=l1_ratio)
        
    def treinar(self, X, y):
        self.modelo.fit(X, y)
        
    def prever(self, X_novo):
        return self.modelo.predict(X_novo)

if __name__ == "__main__":
    enet = ModeloElasticNet(alpha=0.1, l1_ratio=0.7)
    X = [[0, 0], [1, 1], [2, 2]]
    y = [0, 1, 2]
    enet.treinar(X, y)
    print(enet.prever([[1.5, 1.5]]))
