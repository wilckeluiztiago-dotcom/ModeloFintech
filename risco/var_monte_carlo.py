import numpy as np

class VarMonteCarlo:
    def __init__(self, nivel_confianca=0.95, simulacoes=10000):
        self.nivel_confianca = nivel_confianca
        self.simulacoes = simulacoes
        
    def calcular(self, mu, sigma, t=1):
        """
        Calcula VaR via Monte Carlo assumindo distribuição Normal.
        """
        retornos_simulados = np.random.normal(mu, sigma, self.simulacoes)
        percentil = (1 - self.nivel_confianca) * 100
        var = np.percentile(retornos_simulados, percentil)
        return abs(var)

if __name__ == "__main__":
    var = VarMonteCarlo()
    print(f"VaR Monte Carlo: {var.calcular(0, 0.02):.4f}")
