import pandas as pd

class ProjecaoReceita:
    def __init__(self):
        pass
    
    def projetar_revenue(self, usuarios, arpu):
        """
        Receita = Usuários * ARPU
        """
        receita = usuarios * arpu
        if isinstance(receita, pd.Series):
            receita.name = "Receita"
        return receita

if __name__ == "__main__":
    import numpy as np
    usuarios = pd.Series(np.linspace(1000, 5000, 12))
    projecao = ProjecaoReceita()
    print(projecao.projetar_revenue(usuarios, 50).tail())
