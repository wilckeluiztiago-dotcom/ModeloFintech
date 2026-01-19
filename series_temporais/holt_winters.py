from statsmodels.tsa.holtwinters import ExponentialSmoothing
import pandas as pd
import warnings
warnings.filterwarnings("ignore")

class ModeloHoltWinters:
    def __init__(self, tendencia='add', sazonalidade='add', periodos_sazonais=12):
        """
        Holt-Winters (Triple Exponential Smoothing).
        Args:
            tendencia: 'add' ou 'mul'
            sazonalidade: 'add' ou 'mul'
            periodos_sazonais: Número de períodos da sazonalidade (ex: 12 para mensal).
        """
        self.tendencia = tendencia
        self.sazonalidade = sazonalidade
        self.periodos_sazonais = periodos_sazonais
        self.modelo_fit = None
        
    def treinar(self, serie_temporal):
        modelo = ExponentialSmoothing(serie_temporal, 
                                      trend=self.tendencia, 
                                      seasonal=self.sazonalidade, 
                                      seasonal_periods=self.periodos_sazonais)
        self.modelo_fit = modelo.fit()
        
    def prever(self, passos=12):
        if self.modelo_fit:
            return self.modelo_fit.forecast(steps=passos)
        return None

if __name__ == "__main__":
    import numpy as np
    data = np.linspace(0, 20, 50) + np.sin(np.arange(50))*2
    serie = pd.Series(data)
    hw = ModeloHoltWinters(periodos_sazonais=10)
    hw.treinar(serie)
    print(hw.prever(5))
