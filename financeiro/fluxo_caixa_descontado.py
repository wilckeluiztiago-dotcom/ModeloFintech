import numpy as np

class FluxoCaixaDescontado:
    def __init__(self):
        pass
    
    def calcular_valor_presente(self, fluxos_caixa, wacc):
        """
        Calcula o Valor Presente dos Fluxos de Caixa.
        WACC: Weighted Average Cost of Capital.
        """
        valor_presente = 0
        for t, fluxo in enumerate(fluxos_caixa):
            # t+1 porque o primeiro fluxo (index 0) é daqui a 1 período
            fator_desconto = (1 + wacc) ** (t + 1)
            valor_presente += fluxo / fator_desconto
        return valor_presente
    
    def calcular_terminal_value(self, ultimo_fluxo, wacc, taxa_crescimento_perpetuo):
        """
        TV = (FCF * (1+g)) / (WACC - g)
        """
        if wacc <= taxa_crescimento_perpetuo:
            return float('inf') # Modelo Gordom não funciona se g >= WACC
        
        return (ultimo_fluxo * (1 + taxa_crescimento_perpetuo)) / (wacc - taxa_crescimento_perpetuo)

if __name__ == "__main__":
    dcf = FluxoCaixaDescontado()
    fluxos = [100, 120, 140, 160, 180]
    vp = dcf.calcular_valor_presente(fluxos, 0.12)
    print(f"Valor Presente (5 anos): R$ {vp:.2f}")
