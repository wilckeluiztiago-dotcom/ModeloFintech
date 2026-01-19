class LossGivenDefault:
    def __init__(self):
        pass
    
    def calcular_lgd_media(self, recuperacoes, exposicoes_default):
        """
        LGD = 1 - Taxa de Recuperação (Recovery Rate).
        """
        recuperacao_total = sum(recuperacoes)
        exposicao_total = sum(exposicoes_default)
        if exposicao_total == 0:
            return 0.0
        taxa_recuperacao = recuperacao_total / exposicao_total
        return 1 - taxa_recuperacao

    def estimar_lgd_regressao(self, garantias, valor_divida):
        # Exemplo simplificado: quanto maior a garantia, menor a LGD
        cobertura = garantias / valor_divida
        lgd_estimada = max(0, 1 - 0.8 * cobertura) # Assumindo haircut de 20% na garantia
        return lgd_estimada

if __name__ == "__main__":
    lgd = LossGivenDefault()
    print(f"LGD Estimada: {lgd.calcular_lgd_media([100], [500]):.2%}")
