# 📊 Análise de Dados Eleitorais — Comparecimento e Abstenção (SE • 2024)

Este projeto realiza uma **análise exploratória e regressão linear** sobre dados eleitorais do estado de **Sergipe**, com foco na relação entre **comparecimento** e **abstenção** dos eleitores nas eleições de 2024, além de uma análise do comparecimento médio por **grau de escolaridade**.

---

## 🎯 Objetivos

* Analisar o comportamento médio de comparecimento eleitoral por **grau de escolaridade**;
* Verificar a **correlação estatística** entre comparecimento e abstenção;
* Ajustar um **modelo de regressão linear simples** para explicar a relação entre essas variáveis;
* Visualizar os resultados por meio de gráficos estatísticos.

---

## 🗂️ Base de Dados

* **Fonte**: https://dadosabertos.tse.jus.br/dataset/comparecimento-e-abstencao-2024 
* **Abrangência**: Estado de Sergipe
* **Ano**: 2024
* **Formato**: CSV (separado por `;`)

### Principais variáveis utilizadas

* `QT_COMPARECIMENTO` — Quantidade de eleitores que compareceram;
* `QT_ABSTENCAO` — Quantidade de eleitores ausentes;
* `DS_GRAU_ESCOLARIDADE` — Grau de escolaridade do eleitor.

---

## 🛠️ Tecnologias Utilizadas

* **Python 3**
* **Pandas** — Manipulação e análise de dados
* **NumPy** — Operações matemáticas e estatísticas
* **Matplotlib** — Visualização gráfica
* **Seaborn** — Visualizações estatísticas
* **Scikit-learn** — Regressão Linear

---

## 📈 Etapas da Análise

### 1️⃣ Comparecimento médio por escolaridade

Foi realizada uma agregação dos dados para calcular a **média de comparecimento** para cada grau de escolaridade, apresentada em um gráfico de barras.

### 2️⃣ Correlação entre Comparecimento e Abstenção

Utilizou-se o coeficiente de **correlação de Pearson**, calculado com `numpy.corrcoef`, e apresentado em forma de **heatmap**.

📌 Resultado esperado: correlação **negativa forte**, uma vez que maior comparecimento implica menor abstenção.

### 3️⃣ Regressão Linear

A regressão linear simples foi ajustada considerando:

* **Variável independente (X)**: Comparecimento
* **Variável dependente (y)**: Abstenção

O modelo ajustado segue a forma:

```
Abstenção = a · Comparecimento + b
```

Também foi gerado um gráfico de dispersão com a reta de ajuste.

---

## 📊 Resultados

* A correlação obtida confirma uma **relação inversa forte** entre comparecimento e abstenção;
* O coeficiente angular da regressão é negativo, indicando que o aumento no comparecimento reduz a abstenção;
* O modelo é estatisticamente coerente com a lógica do processo eleitoral.

---

## ▶️ Como Executar o Projeto

1. Clone este repositório:

```bash
git clone https://github.com/marcio-henriquemh/Analise-de-dados-Eleitoral-Regressao-Linear.git
```

2. Instale as dependências:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn
```

3. Execute o script principal:

```bash
python regressao_linear.py
```

---

## 📌 Observações

* O projeto tem caráter **educacional e acadêmico**;
* Pode ser facilmente estendido para:

  * Regressão múltipla
  * Análise por município ou zona eleitoral
  * Testes estatísticos adicionais (Spearman, R², resíduos)

---

## 👨‍🎓 Autor

**Márcio Henrique**
Graduando em Engenharia de Computação
Interesse em Análise de Dados, Estatística e Ciência de Dados

---

## 📄 Licença

Este projeto é de uso livre para fins acadêmicos e educacionais.
