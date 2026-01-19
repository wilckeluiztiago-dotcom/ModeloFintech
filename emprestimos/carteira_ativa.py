import pandas as pd

class CarteiraAtiva:
    def __init__(self):
        self.carteira = []
        
    def adicionar_operacao(self, id_operacao, valor, parcelas, taxa_juros):
        operacao = {
            'id': id_operacao,
            'valor_original': valor,
            'saldo_devedor': valor,
            'parcelas_restantes': parcelas,
            'taxa_juros': taxa_juros,
            'status': 'em_dia'
        }
        self.carteira.append(operacao)
        
    def atualizar_carteira(self):
        """
        Simula passagem de um mês (cobrança de juros e amortização simples).
        """
        for op in self.carteira:
            if op['status'] == 'em_dia' and op['saldo_devedor'] > 0:
                juros = op['saldo_devedor'] * op['taxa_juros']
                op['saldo_devedor'] += juros 
                # Assumindo pagamento da parcela
                # ...
                
    def valor_total_carteira(self):
        return sum(op['saldo_devedor'] for op in self.carteira)

if __name__ == "__main__":
    c = CarteiraAtiva()
    c.adicionar_operacao(1, 1000, 12, 0.02)
    print(f"Carteira: {c.valor_total_carteira()}")
