from statsmodels.tsa.arima.model import ARIMA
import pandas as pd
import warnings
warnings.filterwarnings("ignore")

class ModeloARIMA:
    def __init__(self, ordem=(1, 1, 1)):
        """
        Modelo ARIMA (AutoRegressive Integrated Moving Average).
        Args:
            ordem: Tupla (p, d, q).
        """
        self.ordem = ordem
        self.modelo_fit = None
        
    def treinar(self, serie_temporal):
        """
        Treina o modelo.
        Args:
            serie_temporal: Pandas Series com índice datetime.
        """
        modelo = ARIMA(serie_temporal, order=self.ordem)
        self.modelo_fit = modelo.fit()
        
    def prever(self, passos=12):
        if self.modelo_fit:
            return self.modelo_fit.forecast(steps=passos)
        return None

if __name__ == "__main__":
    import numpy as np
    data = np.random.randn(100).cumsum()
    serie = pd.Series(data)
    arima = ModeloARIMA(ordem=(1, 1, 1))
    arima.treinar(serie)
    print(arima.prever(5))
