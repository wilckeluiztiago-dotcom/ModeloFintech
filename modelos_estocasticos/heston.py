import numpy as np
import matplotlib.pyplot as plt

class ModeloHeston:
    def __init__(self, s0, v0, rho, kappa, theta, sigma, dt=0.004, t_total=252):
        """
        Modelo de Heston para volatilidade estocástica.
        dS_t = mu*S_t*dt + sqrt(v_t)*S_t*dW_t^S
        dv_t = kappa*(theta - v_t)*dt + sigma*sqrt(v_t)*dW_t^v
        
        Args:
            s0: Preço inicial.
            v0: Volatilidade inicial.
            rho: Correlação entre dW_t^S e dW_t^v.
            kappa: Taxa de reversão da variância.
            theta: Variância de longo prazo.
            sigma: Volatilidade da variância (vol of vol).
        """
        self.s0 = s0
        self.v0 = v0
        self.rho = rho
        self.kappa = kappa
        self.theta = theta
        self.sigma = sigma
        self.dt = dt
        self.t_total = t_total
        self.mu = 0.05 # Taxa livre de risco assumida constante

    def simular(self, num_caminhos=1):
        prices = np.zeros((self.t_total + 1, num_caminhos))
        variances = np.zeros((self.t_total + 1, num_caminhos))
        prices[0] = self.s0
        variances[0] = self.v0
        
        for t in range(1, self.t_total + 1):
            # Gerando choques correlacionados
            z1 = np.random.normal(0, 1, num_caminhos)
            z2 = np.random.normal(0, 1, num_caminhos)
            w_s = z1
            w_v = self.rho * z1 + np.sqrt(1 - self.rho**2) * z2
            
            # Atualizando variância (usando valor absoluto para evitar negativo no sqrt)
            v_prev = np.maximum(variances[t-1], 0)
            dv = self.kappa * (self.theta - v_prev) * self.dt + self.sigma * np.sqrt(v_prev * self.dt) * w_v
            variances[t] = np.maximum(v_prev + dv, 0)
            
            # Atualizando preço
            ds = self.mu * prices[t-1] * self.dt + np.sqrt(v_prev * self.dt) * prices[t-1] * w_s
            prices[t] = prices[t-1] + ds
            
        return prices, variances

if __name__ == "__main__":
    heston = ModeloHeston(s0=100, v0=0.04, rho=-0.7, kappa=2, theta=0.04, sigma=0.3)
    precos, vars = heston.simular(num_caminhos=5)
    print("Simulação Heston concluída.")
