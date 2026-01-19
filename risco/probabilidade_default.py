import numpy as np

class ProbabilidadeDefault:
    def __init__(self):
        pass
    
    def calcular_pd_historica(self, inadimplentes, total_carteira):
        """PD baseada em taxas históricas."""
        if total_carteira == 0:
            return 0.0
        return inadimplentes / total_carteira
    
    def calcular_pd_merton(self, ativo, divida, mu, sigma, tempo):
        """
        Modelo estrutural de Merton.
        PD = N(-d2)
        """
        from scipy.stats import norm
        d2 = (np.log(ativo / divida) + (mu - 0.5 * sigma**2) * tempo) / (sigma * np.sqrt(tempo))
        # Merton define default quando valor dos ativos < dívida
        # Ajuste padrão da literatura usa d2
        return norm.cdf(-d2)

if __name__ == "__main__":
    pd_calc = ProbabilidadeDefault()
    print(f"PD Histórica: {pd_calc.calcular_pd_historica(50, 1000):.2%}")
