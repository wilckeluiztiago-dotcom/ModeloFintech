class ExposureAtDefault:
    def __init__(self):
        pass
    
    def calcular_ead(self, saldo_devedor, limite_credito, ccf=0.5):
        """
        EAD = Saldo Devedor + CCF * (Limite - Saldo Devedor)
        CCF = Credit Conversion Factor (Fator de Conversão de Crédito)
        """
        disponivel = max(0, limite_credito - saldo_devedor)
        ead = saldo_devedor + ccf * disponivel
        return ead

if __name__ == "__main__":
    ead = ExposureAtDefault()
    resultado = ead.calcular_ead(saldo_devedor=500, limite_credito=1000)
    print(f"EAD: R$ {resultado:.2f}")
