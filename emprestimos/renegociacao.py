class RenegociacaoDivida:
    def __init__(self):
        pass
    
    def calcular_nova_parcela(self, saldo_devedor, novo_prazo, nova_taxa):
        """
        Calcula parcela (Price) para renegociação.
        """
        if nova_taxa == 0:
            return saldo_devedor / novo_prazo
        
        fator = (1 + nova_taxa) ** novo_prazo
        parcela = saldo_devedor * (nova_taxa * fator) / (fator - 1)
        return parcela
    
    def desconto_quitacao(self, saldo_devedor, dias_atraso):
        """
        Oferece desconto baseado no tempo de atraso (política agressiva para recuperação).
        Mais de 360 dias: 50% desconto.
        """
        if dias_atraso > 360:
            return saldo_devedor * 0.5
        if dias_atraso > 180:
            return saldo_devedor * 0.8
        return saldo_devedor

if __name__ == "__main__":
    reneg = RenegociacaoDivida()
    print(f"Nova Parcela: {reneg.calcular_nova_parcela(1000, 24, 0.015):.2f}")
