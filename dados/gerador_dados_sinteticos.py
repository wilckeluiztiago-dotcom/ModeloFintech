import numpy as np
import pandas as pd
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class GeradorDadosFintech:
    def __init__(self, semente=42):
        np.random.seed(semente)
        
    def gerar_usuarios(self, anos=5, users_iniciais=1000, crescimento_medio_mensal=0.10, volatilidade=0.05):
        """
        Gera uma série temporal de número de usuários usando GBM.
        """
        meses = anos * 12
        dt = 1/12
        mu = crescimento_medio_mensal * 12 # Anualizado
        sigma = volatilidade * np.sqrt(12) # Anualizado
        
        caminho = [users_iniciais]
        for _ in range(meses):
            drift = (mu - 0.5 * sigma**2) * dt
            shock = sigma * np.sqrt(dt) * np.random.normal()
            novo_valor = caminho[-1] * np.exp(drift + shock)
            caminho.append(int(novo_valor))
            
        datas = pd.date_range(start="2020-01-01", periods=len(caminho), freq='M')
        return pd.Series(caminho, index=datas, name='usuarios')

    def gerar_faturamento(self, series_usuarios, ticket_medio=25.0):
        """
        Gera faturamento baseado em usuários e ticket médio com ruído.
        """
        ruido = np.random.normal(1, 0.1, len(series_usuarios))
        faturamento = series_usuarios * ticket_medio * ruido
        return pd.Series(faturamento, index=series_usuarios.index, name='faturamento')

    def gerar_dados_carteira_credito(self, series_usuarios, penetracao_credito=0.2, ticket_credito=1000):
        """
        Gera volume da carteira de crédito.
        """
        usuarios_tomadores = (series_usuarios * penetracao_credito * np.random.normal(1, 0.05, len(series_usuarios))).astype(int)
        volume_credito = usuarios_tomadores * ticket_credito
        return pd.Series(volume_credito, index=series_usuarios.index, name='carteira_credito')

if __name__ == "__main__":
    gerador = GeradorDadosFintech()
    usuarios = gerador.gerar_usuarios()
    faturamento = gerador.gerar_faturamento(usuarios)
    print(pd.concat([usuarios, faturamento], axis=1).head())
