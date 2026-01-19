import numpy as np
import matplotlib.pyplot as plt

class ModeloVasicek:
    def __init__(self, r0, kappa, theta, sigma, dt=1/252, t_total=252):
        """
        Modelo Vasicek para taxas de juros (permite taxas negativas).
        dr_t = kappa*(theta - r_t)*dt + sigma*dW_t
        """
        self.r0 = r0
        self.kappa = kappa
        self.theta = theta
        self.sigma = sigma
        self.dt = dt
        self.t_total = t_total
        
    def simular(self, num_caminhos=1):
        rates = np.zeros((self.t_total + 1, num_caminhos))
        rates[0] = self.r0
        
        for t in range(1, self.t_total + 1):
            z = np.random.normal(0, 1, num_caminhos)
            dr = self.kappa * (self.theta - rates[t-1]) * self.dt + self.sigma * np.sqrt(self.dt) * z
            rates[t] = rates[t-1] + dr
            
        return rates

if __name__ == "__main__":
    vasicek = ModeloVasicek(r0=0.05, kappa=0.5, theta=0.08, sigma=0.02)
    taxas = vasicek.simular(num_caminhos=5)
    print("Simulação Vasicek concluída.")
