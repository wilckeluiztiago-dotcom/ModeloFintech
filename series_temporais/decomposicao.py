from statsmodels.tsa.seasonal import seasonal_decompose
import pandas as pd
import matplotlib.pyplot as plt

class DecompositorSerie:
    def __init__(self, modelo='additive', periodo=12):
        self.modelo = modelo
        self.periodo = periodo
        
    def decompor(self, serie_temporal):
        """
        Decompõe a série em Tendência, Sazonalidade e Resíduo.
        """
        resultado = seasonal_decompose(serie_temporal, model=self.modelo, period=self.periodo)
        return resultado
    
    def plotar(self, resultado):
        resultado.plot()
        plt.show()

if __name__ == "__main__":
    import numpy as np
    data = np.linspace(0, 50, 100) + np.sin(np.linspace(0, 20, 100))
    serie = pd.Series(data, index=pd.date_range("2020-01-01", periods=100, freq='M'))
    dec = DecompositorSerie()
    res = dec.decompor(serie)
    print("Decomposição concluída.")
