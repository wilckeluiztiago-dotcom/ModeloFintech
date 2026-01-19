class CalculadoraLTV:
    def __init__(self):
        pass
    
    def calcular_ltv_simples(self, ticket_medio, frequencia_compra, vida_util_meses):
        """
        LTV = (Ticket Médio * Frequência) * Vida Útil
        """
        return ticket_medio * frequencia_compra * vida_util_meses

    def calcular_ltv_margem(self, arpu, margem_bruta, churn_rate):
        """
        LTV = (ARPU * Margem) / Churn Rate
        ARPU: Average Revenue Per User (mensal)
        """
        if churn_rate == 0:
            return float('inf')
        return (arpu * margem_bruta) / churn_rate

if __name__ == "__main__":
    ltv = CalculadoraLTV()
    print(f"LTV (Margem): R$ {ltv.calcular_ltv_margem(50, 0.8, 0.05):.2f}")
