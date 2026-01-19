import pandas as pd

class CustosOperacionais:
    def __init__(self):
        pass
    
    def projetar_custos(self, custos_fixos, custos_variaveis_cliente, total_clientes):
        """
        Custos Totais = Fixos + (Variável Unitário * Clientes)
        """
        custo_variavel_total = custos_variaveis_cliente * total_clientes
        custo_total = custos_fixos + custo_variavel_total
        return custo_total

    def quebra_custos(self, servidores, pessoal, marketing, outros):
        """
        Retorna estrutura de custos categorizada.
        """
        total = servidores + pessoal + marketing + outros
        return {
            'Servidores': servidores,
            'Pessoal': pessoal,
            'Marketing': marketing,
            'Outros': outros,
            'Total': total
        }

if __name__ == "__main__":
    custos = CustosOperacionais()
    print(f"Custo Total: R$ {custos.projetar_custos(50000, 10, 1000):.2f}")
