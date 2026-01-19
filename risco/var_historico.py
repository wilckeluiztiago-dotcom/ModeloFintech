import numpy as np
import pandas as pd

class VarHistorico:
    def __init__(self, nivel_confianca=0.95):
        self.nivel_confianca = nivel_confianca
        
    def calcular(self, retornos):
        """
        Calcula o VaR histórico.
        Args:
            retornos: Série de retornos históricos.
        """
        if isinstance(retornos, list):
            retornos = np.array(retornos)
            
        percentil = (1 - self.nivel_confianca) * 100
        var = np.percentile(retornos, percentil)
        return abs(var)

if __name__ == "__main__":
    retornos = np.random.normal(0, 0.01, 1000)
    var = VarHistorico(0.99)
    print(f"VaR Histórico 99%: {var.calcular(retornos):.4f}")
