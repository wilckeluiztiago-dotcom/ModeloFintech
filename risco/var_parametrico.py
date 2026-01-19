import numpy as np
from scipy.stats import norm

class VarParametrico:
    def __init__(self, nivel_confianca=0.95):
        self.nivel_confianca = nivel_confianca
        
    def calcular(self, media_retorno, desvio_padrao):
        """
        Calcula o VaR Paramétrico (Normal).
        VaR = (mu - z * sigma)
        """
        z_score = norm.ppf(1 - self.nivel_confianca) # Vai ser negativo
        var = -(media_retorno + z_score * desvio_padrao)
        return max(0, var)

if __name__ == "__main__":
    var = VarParametrico(0.95)
    print(f"VaR Paramétrico: {var.calcular(0, 0.02):.4f}")
