import numpy as np
import matplotlib.pyplot as plt

class ModeloCIR:
    def __init__(self, r0, kappa, theta, sigma, dt=1/252, t_total=252):
        """
        Modelo Cox-Ingersoll-Ross para taxas de juros (garante não negatividade).
        dr_t = kappa*(theta - r_t)*dt + sigma*sqrt(r_t)*dW_t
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
            r_prev = np.maximum(rates[t-1], 0) # Segurança numérica
            dr = self.kappa * (self.theta - r_prev) * self.dt + self.sigma * np.sqrt(r_prev * self.dt) * z
            rates[t] = np.maximum(r_prev + dr, 0) # CIR teoricamente não negativo
            
        return rates

if __name__ == "__main__":
    cir = ModeloCIR(r0=0.05, kappa=0.5, theta=0.08, sigma=0.1)
    taxas = cir.simular(num_caminhos=5)
    print("Simulação CIR concluída.")
