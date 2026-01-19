class RodadaInvestimento:
    def __init__(self):
        pass
    
    def calcular_diluicao(self, valuation_pre_money, valor_captado):
        """
        Post-Money = Pre-Money + Captado
        Diluição = Captado / Post-Money
        """
        post_money = valuation_pre_money + valor_captado
        diluicao = valor_captado / post_money
        nova_participacao_fundadores = 1 - diluicao
        return diluicao, post_money

    def simular_rodadas(self, rodadas):
        """
        Simula sequencia de rodadas.
        rodadas: lista de dicts {'pre_money': float, 'captado': float}
        """
        participacao_atual = 1.0
        historico = []
        
        for r in rodadas:
            diluicao, post = self.calcular_diluicao(r['pre_money'], r['captado'])
            participacao_atual *= (1 - diluicao)
            historico.append({
                'post_money': post,
                'diluicao_rodada': diluicao,
                'participacao_restante': participacao_atual
            })
        return historico

if __name__ == "__main__":
    ri = RodadaInvestimento()
    rodadas = [
        {'pre_money': 2000000, 'captado': 500000}, # Seed
        {'pre_money': 10000000, 'captado': 2000000} # Series A
    ]
    print(ri.simular_rodadas(rodadas))
