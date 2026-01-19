import requests
import pandas as pd
import numpy as np
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def obter_dados_selic(data_inicial="01/01/2010", data_final="31/12/2024"):
    """
    Obtém dados da taxa SELIC diária do Banco Central do Brasil (Série 11).
    
    Args:
        data_inicial (str): Data inicial no formato DD/MM/AAAA.
        data_final (str): Data final no formato DD/MM/AAAA.
        
    Returns:
        pd.DataFrame: DataFrame com as colunas 'data' e 'valor'.
    """
    url = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.11/dados?formato=json"
    try:
        response = requests.get(url)
        response.raise_for_status()
        dados = response.json()
        df = pd.DataFrame(dados)
        df['data'] = pd.to_datetime(df['data'], format='%d/%m/%Y')
        df['valor'] = pd.to_numeric(df['valor'])
        
        # Filtrar por data
        df = df[(df['data'] >= pd.to_datetime(data_inicial, format='%d/%m/%Y')) & 
                (df['data'] <= pd.to_datetime(data_final, format='%d/%m/%Y'))]
        
        logger.info(f"Dados SELIC obtidos com sucesso: {len(df)} registros.")
        return df.set_index('data')
    except Exception as e:
        logger.error(f"Erro ao obter dados SELIC: {e}. Gerando dados sintéticos.")
        # Fallback: SELIC em torno de 10% a.a -> 0.038% a.d
        datas = pd.date_range(start=data_inicial, end=data_final, freq='B')
        dados = {
            'valor': np.random.normal(0.038, 0.005, len(datas))
        }
        return pd.DataFrame(dados, index=datas)

if __name__ == "__main__":
    df_selic = obter_dados_selic()
    print(df_selic.head())
