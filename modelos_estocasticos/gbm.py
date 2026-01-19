import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

class MovimentoBrownianoGeometrico:
    def __init__(self, mu, sigma, s0, dt=1, t_total=252):
        """
        Inicializa o modelo GBM.
        dS_t = mu * S_t * dt + sigma * S_t * dW_t
        
        Args:
            mu: Drift (tendência).
            sigma: Volatilidade (risco).
            s0: Valor inicial.
            dt: Passo de tempo.
            t_total: Tempo total (steps).
        """
        self.mu = mu
        self.sigma = sigma
        self.s0 = s0
        self.dt = dt
        self.t_total = t_total
        
    def simular(self, num_caminhos=1):
        """
        Simula caminhos do preço/valor.
        """
        caminhos = np.zeros((self.t_total + 1, num_caminhos))
        caminhos[0] = self.s0
        
        for t in range(1, self.t_total + 1):
            z = np.random.normal(0, 1, num_caminhos)
            # Solução analítica do GBM: S_t = S_0 * exp((mu - 0.5*sigma^2)t + sigma*W_t)
            # Iterativa: S_t = S_{t-1} * exp((mu - 0.5*sigma^2)dt + sigma*sqrt(dt)*Z)
            fator = np.exp((self.mu - 0.5 * self.sigma**2) * self.dt + self.sigma * np.sqrt(self.dt) * z)
            caminhos[t] = caminhos[t-1] * fator
            
        return caminhos

    def visualizar(self, caminhos):
        plt.figure(figsize=(10, 6))
        plt.plot(caminhos)
        plt.title('Simulação Movimento Browniano Geométrico')
        plt.xlabel('Tempo')
        plt.ylabel('Valor')
        plt.show()

if __name__ == "__main__":
    gbm = MovimentoBrownianoGeometrico(mu=0.001, sigma=0.02, s0=100, t_total=100)
    simulacoes = gbm.simular(num_caminhos=5)
    print("Simulação GBM concluída.")
