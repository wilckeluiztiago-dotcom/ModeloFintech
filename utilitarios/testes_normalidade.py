import scipy.stats as stats

class TestesNormalidade:
    def __init__(self):
        pass
    
    def shapiro_wilk(self, dados):
        stat, p = stats.shapiro(dados)
        return stat, p, p > 0.05
    
    def jarque_bera(self, dados):
        stat, p = stats.jarque_bera(dados)
        return stat, p, p > 0.05

if __name__ == "__main__":
    tn = TestesNormalidade()
    print(f"Normal? {tn.shapiro_wilk([1, 2, 3, 2, 1])[2]}")
