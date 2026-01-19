class MargemOperacional:
    def __init__(self):
        pass
    
    def calcular_ebitda(self, receita, custos_operacionais):
        return receita - custos_operacionais
    
    def calcular_margem(self, receita, ebitda):
        if receita == 0:
            return 0.0
        return ebitda / receita

if __name__ == "__main__":
    mo = MargemOperacional()
    print(f"Margem EBITDA: {mo.calcular_margem(1000, 200):.2%}")
