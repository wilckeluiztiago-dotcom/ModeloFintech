class PenetracaoMercado:
    def __init__(self):
        pass
    
    def calcular_market_share(self, clientes_fintech, clientes_totais_mercado):
        """
        Market Share = Clientes Fintech / Total Mercado
        """
        if clientes_totais_mercado == 0:
            return 0.0
        return clientes_fintech / clientes_totais_mercado

    def calcular_tram(self, clientes_potenciais, ticket_medio_anual):
        """
        TAM (Total Addressable Market) = Clientes Potenciais * Valor Anual
        """
        return clientes_potenciais * ticket_medio_anual

if __name__ == "__main__":
    pen = PenetracaoMercado()
    print(f"Market Share: {pen.calcular_market_share(5000, 1000000):.4%}")
