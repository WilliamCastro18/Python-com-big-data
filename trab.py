import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==============================
# Carregamento dos datasets
# ==============================
area_colhida = pd.read_csv('C:/William/python_big_data/Trabalho/harvested_area.csv')
area_plantada = pd.read_csv('C:/William/python_big_data/Trabalho/planted_area.csv')
producao = pd.read_csv('C:/William/python_big_data/Trabalho/production.csv')
rendimento = pd.read_csv('C:/William/python_big_data/Trabalho/yield.csv')

municipios_escolhidos = ["Sorriso (MT)", "São Desidério (BA)", "Sapezal (MT)", "Campo Novo do Parecis (MT)", "Rio Verde (GO)", 
                         "Diamantino (MT)", "Formosa do Rio Preto (BA)", "Nova Ubiratã (MT)", "Pouso Alegre (MG)"]

def filtrar_mg(df):
    return df[[c for c in df.columns if c in municipios_escolhidos or c in ["Grain", "Year"]]]

rendimento = filtrar_mg(rendimento)
producao = filtrar_mg(producao)
area_plantada = filtrar_mg(area_plantada)
area_colhida = filtrar_mg(area_colhida)

# ==============================
# Configuração da página
# ==============================
st.set_page_config(page_title="Análise dos dados agrícolas", page_icon="📊", layout="wide")
st.title("Análise dos Dados Agrícolas")
st.write("Dashboard interativo com unificação dos quatro datasets (produção, rendimento, área plantada e colhida).")

# ==============================
# Barra lateral
# ==============================
st.sidebar.header("Filtros")

grao_escolhido = st.sidebar.selectbox(
    "Selecione um grão:",
    options=rendimento["Grain"].unique()
)

tipo_grafico = st.sidebar.radio(
    "Tipo de gráfico:",
    ["Linha", "Barras"]
)

mostrar_correlacao = st.sidebar.checkbox("Mostrar matriz de correlação")

# ==============================
# Transformação dos datasets (long format)
# ==============================
id_cols = ["Grain", "Year"]

rendimento_long = rendimento.melt(id_vars=id_cols, var_name="Municipality", value_name="Yield")
producao_long = producao.melt(id_vars=id_cols, var_name="Municipality", value_name="Production")
plantada_long = area_plantada.melt(id_vars=id_cols, var_name="Municipality", value_name="PlantedArea")
colhida_long = area_colhida.melt(id_vars=id_cols, var_name="Municipality", value_name="HarvestedArea")

# ==============================
# Mesclando tudo em um único DataFrame
# ==============================
mesclado = (
    rendimento_long
    .merge(producao_long, on=["Grain", "Year", "Municipality"], how="outer")
    .merge(plantada_long, on=["Grain", "Year", "Municipality"], how="outer")
    .merge(colhida_long, on=["Grain", "Year", "Municipality"], how="outer")
)

mesclado = mesclado.fillna(0)

# ==============================
# Criar duas colunas calculadas com NumPy
# ==============================
mesclado["Produtividade_Total"] = np.where(
    mesclado["PlantedArea"] > 0,
    mesclado["Production"] / mesclado["PlantedArea"],
    0
)

mesclado["Dif_Colhida_Plantada"] = mesclado["HarvestedArea"] - mesclado["PlantedArea"]

# ==============================
# Preparação para gráfico
# ==============================
df_grao = mesclado[mesclado["Grain"] == grao_escolhido]

# ==============================
# Gráfico
# ==============================
st.subheader(f"📈 Evolução dos dados – {grao_escolhido}")

fig, ax = plt.subplots(figsize=(8, 4))

if tipo_grafico == "Linha":
    ax.plot(df_grao["Year"], df_grao["Production"], marker="o")
    ax.set_title(f"Evolução da Produção – {grao_escolhido}")
else:
    ax.bar(df_grao["Year"], df_grao["Production"])
    ax.set_title(f"Produção por Ano – {grao_escolhido}")

ax.set_xlabel("Ano")
ax.set_ylabel("Produção")
st.pyplot(fig)

# ==============================
# Matriz de correlação
# ==============================
if mostrar_correlacao:
    st.subheader("🔗 Matriz de Correlação")

    corr_cols = ["Yield", "Production", "PlantedArea", "HarvestedArea",
                 "Produtividade_Total", "Dif_Colhida_Plantada"]

    corr = mesclado[corr_cols].corr()

    fig2, ax2 = plt.subplots(figsize=(6, 5))
    sns.heatmap(corr, annot=True, cmap="viridis", ax=ax2)
    st.pyplot(fig2)

