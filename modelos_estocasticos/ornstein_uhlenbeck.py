import numpy as np
import matplotlib.pyplot as plt

class OrnsteinUhlenbeck:
    def __init__(self, theta, mu, sigma, x0, dt=1, t_total=252):
        """
        Inicializa o processo OU.
        dX_t = theta * (mu - X_t) * dt + sigma * dW_t
        
        Args:
            theta: Velocidade de reversão à média.
            mu: Média de longo prazo.
            sigma: Volatilidade.
            x0: Valor inicial.
            ...
        """
        self.theta = theta
        self.mu = mu
        self.sigma = sigma
        self.x0 = x0
        self.dt = dt
        self.t_total = t_total
        
    def simular(self, num_caminhos=1):
        caminhos = np.zeros((self.t_total + 1, num_caminhos))
        caminhos[0] = self.x0
        
        for t in range(1, self.t_total + 1):
            z = np.random.normal(0, 1, num_caminhos)
            dx = self.theta * (self.mu - caminhos[t-1]) * self.dt + self.sigma * np.sqrt(self.dt) * z
            caminhos[t] = caminhos[t-1] + dx
            
        return caminhos

if __name__ == "__main__":
    ou = OrnsteinUhlenbeck(theta=0.1, mu=0.05, sigma=0.01, x0=0.08)
    simulacoes = ou.simular(num_caminhos=5)
    print("Simulação OU concluída.")
