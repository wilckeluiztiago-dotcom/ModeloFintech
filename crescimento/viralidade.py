class Viralidade:
    def __init__(self):
        pass
    
    def calcular_k_factor(self, convites_por_usuario, taxa_conversao):
        """
        K = i * c
        i: número de convites enviados por cada usuário.
        c: taxa de conversão de cada convite.
        
        Se K > 1: Crescimento Exponencial.
        Se K < 1: Decaimento.
        """
        return convites_por_usuario * taxa_conversao

    def projecao_viral(self, usuarios_iniciais, k_factor, ciclos=5):
        usuarios = [usuarios_iniciais]
        novos = usuarios_iniciais
        for _ in range(ciclos):
            novos = novos * k_factor
            usuarios.append(usuarios[-1] + novos)
        return usuarios

if __name__ == "__main__":
    viral = Viralidade()
    print(f"K-Factor: {viral.calcular_k_factor(5, 0.25):.2f}")
