# 📊 Análise de Dados Agrícolas - Dashboard Interativo

Este projeto consiste em um Dashboard interativo desenvolvido em Python utilizando a biblioteca **Streamlit**. O objetivo é unificar e analisar quatro conjuntos de dados agrícolas (Produção, Rendimento, Área Plantada e Área Colhida) de diversos municípios brasileiros, permitindo a visualização de tendências e insights sobre a safra.

Este trabalho foi desenvolvido como parte da avaliação acadêmica da **Universidade do Vale do Sapucaí (Univás)**.

---

## 👥 Equipe de Desenvolvimento

* **Luiz Antônio**
* **William**
* **Renan Carlos**
* **Isa**

---

## 🛠️ Pré-requisitos e Instalação

Para executar este projeto, você precisará de um ambiente Python configurado. Recomendamos fortemente o uso do **Anaconda** para facilitar o gerenciamento de pacotes.

### 1. Instalar o Anaconda
O Anaconda é uma distribuição de Python que já vem com as principais bibliotecas de Ciência de Dados instaladas (como Pandas e NumPy).
* [Download do Anaconda](https://www.anaconda.com/download)

### 2. Documentação do Streamlit
O Streamlit é a biblioteca responsável por transformar nosso script em um aplicativo web.
* [Guia de Instalação do Streamlit](https://docs-streamlit-io.translate.goog/get-started/installation/command-line?_x_tr_sl=en&_x_tr_tl=pt&_x_tr_hl=pt&_x_tr_pto=tc&_x_tr_hist=true)

---

## 🚀 Configurando o Ambiente

Siga os passos abaixo no seu terminal (Anaconda Prompt ou CMD) para preparar o projeto:

### Passo 1: Navegar até a pasta
Primeiro, acesse o diretório onde você salvou os arquivos do projeto (`trab.py` e os arquivos `.csv`).

```bash
cd caminho/para/a/sua/pasta/do/projeto
# Exemplo: cd C:\Users\Luiz\Documents\Trabalho_Faculdade
```

### Passo 2: Instalar dependências 

Se você instalou o **Anaconda**, as bibliotecas **NumPy** e **Pandas** geralmente já vêm instaladas nativamente.

No entanto, é necessário instalar o **Streamlit** e as bibliotecas gráficas (**Matplotlib** e **Seaborn**). Execute o comando abaixo:

```Bash
pip install streamlit matplotlib seaborn
```

## Configuração Importante: Caminho dos Arquivos

## ⚠️ Configuração Importante: Caminho dos Arquivos

Antes de rodar o código, é obrigatório ajustar o caminho dos arquivos CSV dentro do script Python (trab.py ou o nome que você definiu).

O código original aponta para um diretório específico de um computador. Você deve alterar para o local onde os arquivos estão no seu computador.

Procure por este trecho no início do código:

```Python
# ==============================
# Carregamento dos datasets
# ==============================
# O código original está assim (exemplo):
area_colhida = pd.read_csv('C:\\Users\\luiza\\...\\harvested_area.csv')

# --- COMO VOCÊ DEVE DEIXAR ---
# Se os arquivos CSV estiverem na MESMA pasta do arquivo .py, deixe apenas o nome:
area_colhida = pd.read_csv('harvested_area.csv')
area_plantada = pd.read_csv('planted_area.csv')
producao = pd.read_csv('production.csv')
rendimento = pd.read_csv('yield.csv')
```

## ▶️ Como Rodar o Projeto
Com as bibliotecas instaladas e os caminhos corrigidos, execute o seguinte comando no terminal (dentro da pasta do projeto):

```Bash

streamlit run trab.py
(Substitua trab.py pelo nome do seu arquivo, caso seja diferente).
```

O navegador abrirá automaticamente exibindo o Dashboard.

## 📖 Funcionalidades do Dashboard

O sistema possui uma barra lateral (Sidebar) com filtros dinâmicos:

- Seleção de Grão: Escolha a cultura agrícola (ex: Soja(soy), Milho(corn)) no caso em Inglês.
- Tipo de Dado: Selecione a métrica (Área Plantada, Produção, Rendimento, etc.).

### Tipo de Gráfico:
- Linha: Mostra a evolução histórica (eixo X = Ano).
- Barras: Compara os valores totais por ano.
- Pizza: Mostra a participação percentual de cada município. Nota: Ao selecionar Pizza, a escolha de município único é desativada.
- Município: Filtra a análise para uma cidade específica.

### Opções Extras:
- Mostrar Matriz de Correlação: Exibe um Heatmap (mapa de calor) estatístico.
- Mostrar Dados Brutos: Exibe a tabela completa dos dados filtrados.

## 🧠 Explicação Técnica do Código
Para fins de entendimento acadêmico, o código foi estruturado da seguinte forma:

### Bibliotecas:

- streamlit: Cria a interface gráfica web.
- pandas: Leitura dos CSVs e manipulação das tabelas.
- numpy: Cálculos matemáticos e criação de colunas condicionais.
- matplotlib & seaborn: Geração dos gráficos e visualizações.

### Tratamento de Dados (ETL):

- Função filtrar_cidades: Remove colunas desnecessárias, mantendo apenas os municípios mais produtivos e Pouso Alegre.
- Função .melt(): Transforma os dados de formato largo para longo, facilitando a plotagem.
- Função .merge(): Unifica os 4 arquivos diferentes em um único DataFrame mestre chamado mesclado.

### Engenharia de Atributos:

- Criação da coluna Produtividade_Total (Cálculo: Produção / Área Plantada).
- Criação da coluna Dif_Colhida_Plantada (Cálculo: Área Colhida - Área Plantada) para identificar perdas de safra.

### Insights Automatizados:

O código possui uma lógica final que analisa os dados filtrados e gera, automaticamente, conclusões em texto sobre a tendência de crescimento/queda e identifica o ano de pico produtivo do município selecionado.

1. Compara o Primeiro e último ano (pra dizer se a produção cresceu ou caiu).
2. Avalia a eficiência da Colheita (Comparando diferença média entre área plantada e colhida).
3. Se algum município for selecionado (Identifica o seu melhor resultado).

