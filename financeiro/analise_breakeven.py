class AnaliseBreakeven:
    def __init__(self):
        pass
    
    def calcular_ponto_equilibrio(self, custos_fixos, preco_venda, custo_variavel_unitario):
        """
        Breakeven Point (Unidades) = Custos Fixos / (Preço - Custo Variável)
        Margem de Contribuição = Preço - Custo Variável
        """
        margem_contribuicao = preco_venda - custo_variavel_unitario
        if margem_contribuicao <= 0:
            return float('inf')
        return custos_fixos / margem_contribuicao

    def calcular_breakeven_receita(self, custos_fixos, margem_contribuicao_percentual):
        """
        Breakeven (R$) = Custos Fixos / Margem Contribuição %
        """
        if margem_contribuicao_percentual == 0:
            return float('inf')
        return custos_fixos / margem_contribuicao_percentual

if __name__ == "__main__":
    be = AnaliseBreakeven()
    print(f"Breakeven (Unidades): {be.calcular_ponto_equilibrio(10000, 50, 30):.0f}")
