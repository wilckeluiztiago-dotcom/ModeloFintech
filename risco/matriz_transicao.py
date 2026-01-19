import numpy as np
import pandas as pd

class MatrizTransicao:
    def __init__(self, matriz=None):
        """
        Matriz de Migração de Crédito.
        Linhas: Rating Inicial. Colunas: Rating Final.
        """
        if matriz is None:
            # Exemplo genérico A, B, C, D (Default)
            self.matriz = np.array([
                [0.90, 0.08, 0.02, 0.00],
                [0.05, 0.85, 0.08, 0.02],
                [0.01, 0.10, 0.80, 0.09],
                [0.00, 0.00, 0.00, 1.00]
            ])
        else:
            self.matriz = np.array(matriz)
            
    def projetar_carteira(self, vetor_inicial, periodos=1):
        """
        Projeta a distribuição da carteira após n períodos.
        """
        matriz_projetada = np.linalg.matrix_power(self.matriz, periodos)
        return np.dot(vetor_inicial, matriz_projetada)

if __name__ == "__main__":
    mt = MatrizTransicao()
    carteira = [100, 50, 20, 0] # 100 A, 50 B, 20 C, 0 D
    print(f"Projeção 1 ano: {mt.projetar_carteira(carteira)}")
