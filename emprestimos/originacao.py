class OriginacaoCredito:
    def __init__(self):
        pass
    
    def aprovar_emprestimo(self, score_cliente, score_corte, renda, limite_renda=0.3):
        """
        Regra simples de aprovação.
        """
        if score_cliente >= score_corte:
            # Capacidade de pagamento
            capacidade_parcela = renda * limite_renda
            return True, capacidade_parcela
        return False, 0.0
    
    def calcular_taxa_juros(self, score_cliente, taxa_base_selic, spread_risco_base):
        """
        Taxa = Selic + Spread Ajustado pelo Risco
        Quanto maior o score, menor o spread.
        """
        fator_ajuste = 1000 / (score_cliente + 1) # Exemplo: Score 500 -> Fator ~2
        spread_final = spread_risco_base * fator_ajuste
        return taxa_base_selic + spread_final

if __name__ == "__main__":
    orig = OriginacaoCredito()
    aprovado, limite = orig.aprovar_emprestimo(700, 600, 5000)
    print(f"Aprovado: {aprovado}, Limite Parcela: {limite}")
