import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

class AnaliseCorrelacao:
    def __init__(self):
        pass
    
    def calcular_matriz(self, df):
        return df.corr()
    
    def plotar_heatmap(self, df):
        plt.figure(figsize=(10, 8))
        sns.heatmap(df.corr(), annot=True, cmap='coolwarm')
        plt.title('Matriz de Correlação')
        plt.show()

if __name__ == "__main__":
    df = pd.DataFrame({'A': [1, 2, 3], 'B': [2, 4, 6], 'C': [1, 0, 1]})
    corr = AnaliseCorrelacao()
    print(corr.calcular_matriz(df))
