class ProvisionamentoProvisorio:
    def __init__(self):
        # Tabela referencial Bacen Resolução 2682 (simplificada)
        self.tabela_provisao = {
            'AA': 0.0,
            'A': 0.005,
            'B': 0.01,
            'C': 0.03,
            'D': 0.10,
            'E': 0.30,
            'F': 0.50,
            'G': 0.70,
            'H': 1.00
        }
        
    def calcular_provisao(self, saldo_devedor, rating):
        """
        Calcula valor a ser provisionado (PCLD).
        """
        percentual = self.tabela_provisao.get(rating, 1.0)
        return saldo_devedor * percentual

if __name__ == "__main__":
    pp = ProvisionamentoProvisorio()
    print(f"Provisão (Rating D, Saldo 1000): {pp.calcular_provisao(1000, 'D')}")
