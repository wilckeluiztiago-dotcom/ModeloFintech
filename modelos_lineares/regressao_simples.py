import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

class ModeloRegressaoSimples:
    def __init__(self):
        self.modelo = LinearRegression()
        
    def treinar(self, x, y):
        """
        Treina o modelo de regressão linear simples.
        Args:
            x (array-like): Variável independente (ex: investimento em marketing).
            y (array-like): Variável dependente (ex: novos usuários).
        """
        x_reshaped = np.array(x).reshape(-1, 1)
        self.modelo.fit(x_reshaped, y)
        
    def prever(self, x_novo):
        x_reshaped = np.array(x_novo).reshape(-1, 1)
        return self.modelo.predict(x_reshaped)
    
    def coeficientes(self):
        return self.modelo.coef_, self.modelo.intercept_

if __name__ == "__main__":
    modelo = ModeloRegressaoSimples()
    # Dados de exemplo: Investimento vs Usuários
    investimento = [1000, 2000, 3000, 4000, 5000]
    usuarios = [100, 250, 320, 500, 600]
    modelo.treinar(investimento, usuarios)
    print(f"Previsão para 6000: {modelo.prever([6000])}")
