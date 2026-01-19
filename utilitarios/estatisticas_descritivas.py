import pandas as pd
import scipy.stats as stats

class EstatisticasDescritivas:
    def __init__(self):
        pass
    
    def descrever(self, dados):
        """
        Retorna describe pandas + skewness/kurtosis.
        """
        df = pd.DataFrame(dados)
        desc = df.describe()
        desc.loc['skew'] = df.skew()
        desc.loc['kurtosis'] = df.kurtosis()
        return desc

if __name__ == "__main__":
    import numpy as np
    est = EstatisticasDescritivas()
    print(est.descrever(np.random.normal(0, 1, 100)))
