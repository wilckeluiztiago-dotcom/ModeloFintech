import pandas as pd
import numpy as np
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def obter_dados_ibovespa(data_inicial="2010-01-01", data_final="2024-12-31"):
    """
    Obtém dados históricos do IBOVESPA.
    Tenta utilizar a biblioteca yfinance. Caso falhe, gera dados sintéticos correlacionados
    para garantir o funcionamento do modelo.
    
    Args:
        data_inicial (str): Data inicial no formato YYYY-MM-DD.
        data_final (str): Data final no formato YYYY-MM-DD.
        
    Returns:
        pd.DataFrame: DataFrame com as colunas 'Open', 'High', 'Low', 'Close', 'Volume'.
    """
    try:
        import yfinance as yf
        logger.info("Tentando obter dados via yfinance...")
        ticker = "^BVSP"
        df = yf.download(ticker, start=data_inicial, end=data_final, progress=False)
        if not df.empty:
            logger.info(f"Dados IBOVESPA obtidos via yfinance: {len(df)} registros.")
            return df
    except ImportError:
        logger.warning("yfinance não instalado. Gerando dados sintéticos.")
    except Exception as e:
        logger.warning(f"Erro ao acessar yfinance: {e}. Gerando dados sintéticos.")

    # Fallback: Dados Sintéticos (Movimento Browniano Geométrico com Drift positivo)
    logger.info("Gerando dados sintéticos para IBOVESPA (Fallback).")
    datas = pd.date_range(start=data_inicial, end=data_final, freq='B')
    n = len(datas)
    # Parâmetros estimados históricos
    mu = 0.0004  # Drift diário aproximado
    sigma = 0.015 # Volatilidade diária aproximada
    S0 = 60000   # Valor inicial aproximado em 2010
    
    dt = 1
    shocks = np.random.normal(0, 1, n)
    caminho = np.exp((mu - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * shocks)
    caminho[0] = 1
    precos = S0 * np.cumprod(caminho)
    
    df = pd.DataFrame(index=datas)
    df['Close'] = precos
    df['Open'] = precos * (1 + np.random.normal(0, 0.005, n))
    df['High'] = df[['Open', 'Close']].max(axis=1) * (1 + abs(np.random.normal(0, 0.005, n)))
    df['Low'] = df[['Open', 'Close']].min(axis=1) * (1 - abs(np.random.normal(0, 0.005, n)))
    df['Volume'] = np.random.randint(1000000, 10000000, n)
    
    return df

if __name__ == "__main__":
    df_ibov = obter_dados_ibovespa()
    print(df_ibov.head())
    print(df_ibov.tail())
