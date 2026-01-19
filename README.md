# Modelo Matemático de Fintechs no Brasil 🇧🇷

Este projeto implementa um sistema completo de modelagem matemática para Fintechs operando no cenário brasileiro. O sistema é composto por **60 módulos** em Python, cobrindo aquisição de dados, modelos estocásticos, risco de crédito, crescimento e finanças.

**Autor:** Luiz Tiago Wilcke

## Funcionalidades Principais 🚀

### 1. Dados Econômicos 📊
- Coleta automática de dados do Banco Central (SELIC, IPCA, PIB, Câmbio).
- Simulação de dados da Bovespa e demografia.

### 2. Modelos Estocásticos 🎲
- Movimento Browniano Geométrico (GBM).
- Processos de Retorno à Média (Ornstein-Uhlenbeck, Vasicek).
- Modelos de Volatilidade (Heston, GARCH).

### 3. Risco de Crédito ⚠️
- Credit Scoring e PD (Probabilidade de Default).
- LGD (Loss Given Default) e EAD (Exposure at Default).
- VaR (Value at Risk) Histórico, Paramétrico e Monte Carlo.
- Stress Testing e Matrizes de Transição.

### 4. Crescimento (Growth) 📈
- Aquisição de usuários (Bass Diffusion).
- Viralidade (K-Factor) e Churn Rate.
- LTV (Lifetime Value) e CAC (Custo de Aquisição).

### 5. Financeiro 💰
- Projeção de Receita e Fluxo de Caixa Descontado (DCF).
- Análise de Breakeven e Margens.
- Simulação de Rodadas de Investimento (Funding Rounds).

## Como Executar

1. Instale as dependências:
```bash
pip install pandas numpy matplotlib seaborn statsmodels scikit-learn requests arch prophet
```

2. Execute o script principal:
```bash
python3 fintech_br/main.py
```

3. O sistema irá:
    - Coletar/gerar dados.
    - Executar todas as simulações.
    - Gerar **30 gráficos** detalhados no diretório de execução.

## Estrutura do Projeto

O projeto está organizado em pacotes temáticos dentro de `fintech_br/`:
- `dados/`: Aquisição de dados.
- `modelos_estocasticos/`: SDEs.
- `modelos_lineares/`: Regressões.
- `series_temporais/`: Previsão.
- `risco/`: Modelagem de crédito e mercado.
- `crescimento/`: Métricas de startup.
- `financeiro/`: Valuation e contabilidade.
- `emprestimos/`: Gestão de carteira.
- `utilitarios/`: Estatística e visualização.

