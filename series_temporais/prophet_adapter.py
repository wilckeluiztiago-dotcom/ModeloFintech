import pandas as pd
import logging
try:
    from prophet import Prophet
except ImportError:
    Prophet = None

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class AdaptadorProphet:
    def __init__(self, sazonalidade_diaria=True):
        self.modelo = None
        self.sazonalidade_diaria = sazonalidade_diaria
        
    def treinar(self, df):
        """
        Args:
            df: DataFrame com colunas 'ds' (data) e 'y' (valor).
        """
        if Prophet is None:
            logger.warning("Prophet não instalado.")
            return

        self.modelo = Prophet(daily_seasonality=self.sazonalidade_diaria)
        self.modelo.fit(df)
        
    def prever(self, periodos=30):
        if self.modelo:
            futuro = self.modelo.make_future_dataframe(periods=periodos)
            previsao = self.modelo.predict(futuro)
            return previsao[['ds', 'yhat', 'yhat_lower', 'yhat_upper']].tail(periodos)
        return None

if __name__ == "__main__":
    # Exemplo simples
    df = pd.DataFrame({
        'ds': pd.date_range(start='2020-01-01', periods=100),
        'y': np.random.randn(100).cumsum()
    })
    prophet = AdaptadorProphet()
    prophet.treinar(df)
    print(prophet.prever(5))
