from sklearn.linear_model import LogisticRegression
import pandas as pd
import numpy as np

class ScoreCredito:
    def __init__(self):
        self.modelo = LogisticRegression(class_weight='balanced')
        
    def treinar(self, X, y):
        """
        Treina um modelo de credit scoring.
        Args:
            X: Features do cliente (idade, renda, histórico).
            y: Status (0 = bom, 1 = default).
        """
        self.modelo.fit(X, y)
        
    def prever_probabilidade(self, X_novo):
        # Retorna probabilidade de default (classe 1)
        return self.modelo.predict_proba(X_novo)[:, 1]
    
    def criar_score(self, X_novo):
        """Transforma a probabilidade em um score de 0 a 1000."""
        probs = self.prever_probabilidade(X_novo)
        score = (1 - probs) * 1000
        return score.astype(int)

if __name__ == "__main__":
    X = [[25, 5000], [40, 10000], [20, 1000]] # Idade, Renda
    y = [0, 0, 1]
    score = ScoreCredito()
    score.treinar(X, y)
    print(score.criar_score([[30, 4000]]))
