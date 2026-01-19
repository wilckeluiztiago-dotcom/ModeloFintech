import pandas as pd

class CalculadoraChurn:
    def __init__(self):
        pass
    
    def calcular_churn_rate(self, usuarios_inicio, usuarios_fim, novos_usuarios):
        """
        Churn Rate = (Usuarios Inicio + Novos - Usuarios Fim) / Usuarios Inicio
        """
        perda = (usuarios_inicio + novos_usuarios) - usuarios_fim
        if usuarios_inicio == 0:
            return 0.0
        return perda / usuarios_inicio

if __name__ == "__main__":
    calc = CalculadoraChurn()
    # Começou com 100, entraram 20, terminou com 110 (perdeu 10)
    print(f"Churn Rate: {calc.calcular_churn_rate(100, 110, 20):.2%}")
