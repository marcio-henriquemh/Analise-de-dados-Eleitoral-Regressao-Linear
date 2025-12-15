import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LinearRegression
import seaborn as sns

dados = pd.read_csv(
    "/home/marciohenrique/UFS/Projeto Analise de Dados/Regressao LInear/comparecimento_abstencao_2024_SE.csv",
    sep=';',
    encoding='latin-1'
)


# ANÁLISE POR ESCOLARIDADE

grupo = dados.groupby('DS_GRAU_ESCOLARIDADE')['QT_COMPARECIMENTO'].mean()

plt.figure(figsize=(10,6))
grupo.sort_values().plot(kind='bar')
plt.ylabel('Média de Comparecimento')
plt.title('Comparecimento médio por Grau de Escolaridade')
plt.show()

# CORRELAÇÃO

x_compareceu = dados['QT_COMPARECIMENTO'].values
y_abstencao = dados['QT_ABSTENCAO'].values

correlacao = np.corrcoef(x_compareceu, y_abstencao)

plt.figure(figsize=(6,4))
sns.heatmap(
    correlacao,
    annot=True,
    cmap='coolwarm',
    fmt=".2f",
    xticklabels=['Comparecimento', 'Abstenção'],
    yticklabels=['Comparecimento', 'Abstenção']
)
plt.title('Correlação entre Comparecimento e Abstenção')
plt.show()


# REGRESSÃO LINEAR

X = x_compareceu.reshape(-1, 1)
y = y_abstencao

modelo = LinearRegression()
modelo.fit(X, y)

print("Coeficiente angular:", modelo.coef_[0])
print("Intercepto:", modelo.intercept_)
#grafico de ajuste

plt.scatter(X,y)
plt.plot(X,modelo.predict(X), color= 'red')
plt.show()
