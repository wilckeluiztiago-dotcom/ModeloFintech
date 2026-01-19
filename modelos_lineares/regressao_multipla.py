import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

class ModeloRegressaoMultipla:
    def __init__(self):
        self.modelo = LinearRegression()
        
    def treinar(self, X, y):
        """
        Args:
            X (DataFrame/array): Variáveis independentes (ex: marketing, qtd vendedores).
            y (array): Variável dependente.
        """
        self.modelo.fit(X, y)
        
    def prever(self, X_novo):
        return self.modelo.predict(X_novo)
    
    def obter_coeficientes(self):
        return self.modelo.coef_, self.modelo.intercept_

if __name__ == "__main__":
    modelo = ModeloRegressaoMultipla()
    X = [[1000, 2], [2000, 4], [3000, 5]] # Marketing, Vendedores
    y = [100, 250, 320]
    modelo.treinar(X, y)
    print(f"Predição: {modelo.prever([[4000, 6]])}")
