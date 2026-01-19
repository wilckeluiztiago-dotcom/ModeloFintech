from arch import arch_model
import pandas as pd
import numpy as np
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ModeloGARCH:
    def __init__(self, p=1, q=1):
        """
        GARCH(p,q) para modelagem de volatilidade.
        """
        self.p = p
        self.q = q
        self.modelo_fit = None
        
    def treinar(self, retornos):
        """
        Args:
            retornos: Série de retornos financeiros (percentual).
        """
        try:
            modelo = arch_model(retornos, vol='Garch', p=self.p, q=self.q)
            self.modelo_fit = modelo.fit(disp='off')
        except Exception as e:
            logger.error(f"Erro ao treinar GARCH: {e}")
            
    def prever_volatilidade(self, horizonte=5):
        if self.modelo_fit:
            forecasts = self.modelo_fit.forecast(horizon=horizonte)
            return np.sqrt(forecasts.variance.values[-1, :])
        return None

if __name__ == "__main__":
    retornos = pd.Series(np.random.normal(0, 1, 1000))
    garch = ModeloGARCH()
    garch.treinar(retornos)
    print(garch.prever_volatilidade(5))
