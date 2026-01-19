import numpy as np
import matplotlib.pyplot as plt

class ModeloBass:
    def __init__(self, p=0.03, q=0.38, m=100000):
        """
        Modelo de Difusão de Bass.
        Args:
            p: Coeficiente de inovação.
            q: Coeficiente de imitação.
            m: Mercado potencial total.
        """
        self.p = p
        self.q = q
        self.m = m
        
    def prever_adocoes(self, t):
        """
        Retorna adoções acumuladas no tempo t.
        Formula: N(t) = m * (1 - exp(-(p+q)t)) / (1 + (q/p)*exp(-(p+q)t))
        """
        numerador = 1 - np.exp(-(self.p + self.q) * t)
        denominador = 1 + (self.q / self.p) * np.exp(-(self.p + self.q) * t)
        return self.m * (numerador / denominador)

if __name__ == "__main__":
    bass = ModeloBass()
    tempos = np.linspace(0, 10, 11)
    adocoes = [bass.prever_adocoes(t) for t in tempos]
    print(f"Adoções no ano 5: {adocoes[5]:.0f}")
