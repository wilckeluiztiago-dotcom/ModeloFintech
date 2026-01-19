class CalculadoraCAC:
    def __init__(self):
        pass
    
    def calcular_cac(self, custo_marketing, custo_vendas, novos_clientes):
        """
        CAC = (Custo Marketing + Custo Vendas) / Novos Clientes
        """
        if novos_clientes == 0:
            return 0.0
        return (custo_marketing + custo_vendas) / novos_clientes
    
    def tempo_recuperacao_cac(self, cac, margem_contribuicao_media):
        """
        Payback Period = CAC / Margem de Contribuição Mensal
        """
        if margem_contribuicao_media == 0:
            return float('inf')
        return cac / margem_contribuicao_media

if __name__ == "__main__":
    calc = CalculadoraCAC()
    cac = calc.calcular_cac(10000, 5000, 100)
    print(f"CAC: R$ {cac:.2f}")
