class GestaoInadimplencia:
    def __init__(self):
        pass
    
    def classificar_atraso(self, dias_atraso):
        """
        Classificação Bacen (Exemplo simplificado).
        """
        if dias_atraso <= 0: return "AA"
        if dias_atraso <= 15: return "A"
        if dias_atraso <= 30: return "B"
        if dias_atraso <= 60: return "C"
        if dias_atraso <= 90: return "D"
        if dias_atraso <= 120: return "E"
        if dias_atraso <= 150: return "F"
        if dias_atraso <= 180: return "G"
        return "H"

    def calcular_multa_juros(self, valor_parcela, dias_atraso, multa=0.02, juros_mora_dia=0.00033):
        """
        Multa 2% + 1% ao mês (pro rata die).
        """
        if dias_atraso <= 0:
            return 0.0
        valor_multa = valor_parcela * multa
        valor_juros = valor_parcela * juros_mora_dia * dias_atraso
        return valor_multa + valor_juros

if __name__ == "__main__":
    gi = GestaoInadimplencia()
    print(f"Classificação 45 dias: {gi.classificar_atraso(45)}")
