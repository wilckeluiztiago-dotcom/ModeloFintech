import pandas as pd
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def obter_dados_populacao():
    """
    Retorna dados anuais da população brasileira (Estimativas IBGE).
    Dados hardcoded para simplificação e robustez, cobrindo 2010-2024.
    
    Returns:
        pd.DataFrame: DataFrame com índice 'ano' e coluna 'populacao'.
    """
    # Dados aproximados baseados no IBGE/Projeções
    dados = {
        'ano': range(2010, 2025),
        'populacao': [
            195713635, 197514534, 199321454, 201062789, 202799518, # 2010-2014
            204482459, 206163058, 207833831, 209469333, 211049527, # 2015-2019
            212559417, 213317639, 214300000, 215000000, 216000000  # 2020-2024 (Estimados)
        ]
    }
    
    df = pd.DataFrame(dados)
    df.set_index('ano', inplace=True)
    logger.info("Dados demográficos carregados.")
    return df

def obter_dados_populacao_economicamente_ativa():
    """
    Retorna estimativa da População Economicamente Ativa (PEA).
    Aproximadamente 63% da população total.
    """
    df_pop = obter_dados_populacao()
    df_pop['pea'] = (df_pop['populacao'] * 0.63).astype(int)
    return df_pop[['pea']]

if __name__ == "__main__":
    print(obter_dados_populacao())
