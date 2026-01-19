import numpy as np
import matplotlib.pyplot as plt

class JumpDiffusion:
    def __init__(self, s0, mu, sigma, lambda_jump, mu_jump, sigma_jump, dt=1/252, t_total=252):
        """
        Merton Jump Diffusion Model.
        Adiciona saltos de Poisson ao GBM.
        """
        self.s0 = s0
        self.mu = mu
        self.sigma = sigma
        self.lambda_jump = lambda_jump # Intensidade do salto (saltos por ano)
        self.mu_jump = mu_jump # Média do log do tamanho do salto
        self.sigma_jump = sigma_jump # Desvio padrão do log do tamanho do salto
        self.dt = dt
        self.t_total = t_total
        
    def simular(self, num_caminhos=1):
        prices = np.zeros((self.t_total + 1, num_caminhos))
        prices[0] = self.s0
        
        for t in range(1, self.t_total + 1):
            z = np.random.normal(0, 1, num_caminhos)
            # Salto
            n_jumps = np.random.poisson(self.lambda_jump * self.dt, num_caminhos)
            jump_factor = np.exp(n_jumps * self.mu_jump + np.sqrt(n_jumps) * self.sigma_jump * np.random.normal(0, 1, num_caminhos))
            
            # Parte contínua
            diffusion = np.exp((self.mu - 0.5 * self.sigma**2) * self.dt + self.sigma * np.sqrt(self.dt) * z)
            
            prices[t] = prices[t-1] * diffusion * jump_factor
            
        return prices

if __name__ == "__main__":
    mjd = JumpDiffusion(s0=100, mu=0.1, sigma=0.2, lambda_jump=5, mu_jump=0, sigma_jump=0.1)
    sim = mjd.simular(num_caminhos=5)
    print("Simulação Merton Jump Diffusion concluída.")
