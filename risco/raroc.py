class CalculadoraRAROC:
    def __init__(self):
        pass
    
    def calcular(self, receita, custos, perda_esperada, capital_economico):
        """
        RAROC = (Receita - Custos - Perda Esperada) / Capital Econômico
        """
        lucro_liquido_risco = receita - custos - perda_esperada
        if capital_economico == 0:
            return 0.0
        return lucro_liquido_risco / capital_economico

if __name__ == "__main__":
    raroc = CalculadoraRAROC()
    print(f"RAROC: {raroc.calcular(1000, 400, 50, 2000):.2%}")
