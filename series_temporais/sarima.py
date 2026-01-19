from statsmodels.tsa.statespace.sarimax import SARIMAX
import pandas as pd
import warnings
warnings.filterwarnings("ignore")

class ModeloSARIMA:
    def __init__(self, ordem=(1, 1, 1), ordem_sazonal=(1, 1, 1, 12)):
        """
        Modelo SARIMA (Sazonal ARIMA).
        Args:
            ordem: (p, d, q)
            ordem_sazonal: (P, D, Q, s)
        """
        self.ordem = ordem
        self.ordem_sazonal = ordem_sazonal
        self.modelo_fit = None
        
    def treinar(self, serie_temporal):
        modelo = SARIMAX(serie_temporal, 
                         order=self.ordem, 
                         seasonal_order=self.ordem_sazonal,
                         enforce_stationarity=False,
                         enforce_invertibility=False)
        self.modelo_fit = modelo.fit(disp=False)
        
    def prever(self, passos=12):
        if self.modelo_fit:
            return self.modelo_fit.forecast(steps=passos)
        return None

if __name__ == "__main__":
    import numpy as np
    data = np.linspace(0, 100, 100) + np.sin(np.linspace(0, 20, 100))*10 + np.random.randn(100)
    serie = pd.Series(data)
    sarima = ModeloSARIMA()
    sarima.treinar(serie)
    print(sarima.prever(5))
