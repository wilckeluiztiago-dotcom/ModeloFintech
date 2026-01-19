import statsmodels.api as sm
import numpy as np

class ModeloGLM:
    def __init__(self, familia=sm.families.Gaussian()):
        """
        Args:
            familia: Família da distribuição (Gaussian, Binomial, Poisson, etc).
                     Padrão: Gaussian (equivalente a OLS).
        """
        self.familia = familia
        self.modelo_treinado = None
        
    def treinar(self, endog, exog):
        """
        Args:
            endog: Variável dependente.
            exog: Variáveis independentes.
        """
        exog = sm.add_constant(exog)
        glm_model = sm.GLM(endog, exog, family=self.familia)
        self.modelo_treinado = glm_model.fit()
        
    def resumo(self):
        if self.modelo_treinado:
            return self.modelo_treinado.summary()
        return "Modelo não treinado."

if __name__ == "__main__":
    # Exemplo Poisson (boas para contagens, ex: número de defaults)
    y = [1, 2, 5, 2, 8]
    x = range(5)
    modelo = ModeloGLM(familia=sm.families.Poisson())
    modelo.treinar(y, x)
    print(modelo.resumo())
