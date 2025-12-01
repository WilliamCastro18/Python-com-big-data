import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==============================
# Carregamento dos datasets
# ==============================
# Mantive os seus caminhos originais conforme solicitado
area_colhida = pd.read_csv('C:/Users/Isabelli/Documents/TRABALHOGUSTAVO/Python-com-big-data/Trabalho/harvested_area.csv')
area_plantada = pd.read_csv('C:/Users/Isabelli/Documents/TRABALHOGUSTAVO/Python-com-big-data/Trabalho/planted_area.csv')
producao = pd.read_csv('C:/Users/Isabelli/Documents/TRABALHOGUSTAVO/Python-com-big-data/Trabalho/production.csv')
rendimento = pd.read_csv('C:/Users/Isabelli/Documents/TRABALHOGUSTAVO/Python-com-big-data/Trabalho/yield.csv')

municipios_escolhidos = ["Sorriso (MT)", "São Desidério (BA)", "Sapezal (MT)", "Campo Novo do Parecis (MT)", "Rio Verde (GO)", 
                         "Diamantino (MT)", "Formosa do Rio Preto (BA)", "Nova Ubiratã (MT)", "Pouso Alegre (MG)"]

def filtrar_cidades(df):
    return df[[c for c in df.columns if c in municipios_escolhidos or c in ["Grain", "Year"]]]

rendimento = filtrar_cidades(rendimento)
producao = filtrar_cidades(producao)
area_plantada = filtrar_cidades(area_plantada)
area_colhida = filtrar_cidades(area_colhida)

# ==============================
# Configuração da página
# ==============================
st.set_page_config(page_title="Análise dos dados agrícolas", page_icon="📊", layout="wide")
st.title("Análise dos Dados Agrícolas")
st.write("Dashboard interativo com unificação dos quatro datasets (produção, rendimento, área plantada e colhida).\n" 
"Com a função de ser uma análise exploratória dos dados com o objetivo de identificar tendências e insight da safra,"
" facilitando a visualização dos dados com gráficos em linhas, barras, pizza e municípios.\n" 
"A base de dados contém as informações sobre:\n"
"- Área plantada\n" 
"- Área colhida\n" 
"- Produção\n" 
"- Rendimento\n" 
"- Relação colhida/plantada\n" 
"- Produtividade total\n"
"Todos esses dados sendo colhidos com base nos tipos de grãos, ano e município.\n"
)

# ==============================
# Barra lateral
# ==============================
st.sidebar.header("Filtros")

grao_escolhido = st.sidebar.selectbox(
    "Selecione um grão:",
    options=rendimento["Grain"].unique()
)

conteudo_escolhido = st.sidebar.selectbox(
    "Selecione o dado que irá aparecer no gráfico",
    options=["Área plantada", "Área colhida", "Produção", "Rendimento", "Relação Colhida/Plantada", "Produtividade Total"]
)

mapa_colunas = {
    "Área plantada": "PlantedArea",
    "Área colhida": "HarvestedArea",
    "Produção": "Production",
    "Rendimento": "Yield",
    "Relação Colhida/Plantada": "Dif_Colhida_Plantada",
    "Produtividade Total": "Produtividade_Total"
}

coluna_escolhida = mapa_colunas[conteudo_escolhido]

tipo_grafico = st.sidebar.radio(
    "Tipo de gráfico:",
    ["Linha", "Barras", "Pizza"]
)

if tipo_grafico != "Pizza":
    municipio = st.sidebar.selectbox(
    "Selecione um município",
    options=municipios_escolhidos
    )
else:
    municipio = None
    st.sidebar.info("O gráfico de Pizza considera todos os municípios — seleção desativada.")

mostrar_correlacao = st.sidebar.checkbox("Mostrar matriz de correlação")

mostrar_dados_brutos = st.sidebar.checkbox("Mostrar dados brutos")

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
df_grao_municipio = df_grao[df_grao["Municipality"] == municipio]

# Correção preventiva para evitar erro caso o dataframe esteja vazio no filtro
if not df_grao_municipio.empty:
    resumo = df_grao_municipio[coluna_escolhida].describe()[["mean", "50%", "min", "max"]]
else:
    resumo = None

# ==============================
# Gráfico
# ==============================
st.subheader(f"📈 Evolução dos dados – {grao_escolhido}")

fig, ax = plt.subplots(figsize=(8, 4))

if tipo_grafico == "Linha":
    ax.plot(df_grao_municipio["Year"], df_grao_municipio[coluna_escolhida], marker="o")
    ax.set_title(f"Evolução de {coluna_escolhida} – {grao_escolhido}")
elif tipo_grafico == "Barras":
    ax.bar(df_grao_municipio["Year"], df_grao_municipio[coluna_escolhida])
    ax.set_title(f"{coluna_escolhida} por Ano – {grao_escolhido}")
else:
    df_pizza = df_grao.groupby("Municipality")[coluna_escolhida].sum()
    df_pizza = df_pizza[df_pizza > 0]

    fig, ax = plt.subplots(figsize=(6, 6))
    ax.pie(df_pizza.values, labels=df_pizza.index, autopct="%1.1f%%", startangle=90)
    ax.set_title(f"Participação dos Municípios – {grao_escolhido} ({coluna_escolhida})")

st.pyplot(fig)

# ==============================
# Resumo Estatístico
# ==============================

if tipo_grafico != "Pizza" and resumo is not None:
    st.subheader("📊 Resumo Estatístico")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Média", f"{resumo['mean']:.2f}")
    col2.metric("Mediana", f"{resumo['50%']:.2f}")
    col3.metric("Mínimo", f"{resumo['min']:.2f}")
    col4.metric("Máximo", f"{resumo['max']:.2f}")

# ==============================
# Dados Brutos
# ==============================
if mostrar_dados_brutos:
    st.subheader("📄 Dados Brutos")

    with st.expander("Mostrar dados brutos"):
        st.dataframe(df_grao)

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

# ==============================
# ADICIONADO: Conclusão e Insights Interpretativos
# (Conforme solicitado pelo William)
# ==============================
st.markdown("---")
st.subheader("💡 Conclusões e Insights")

# 1. Insight Geral sobre a Tendência (Cálculo simples comparando início e fim)
ano_inicial = df_grao["Year"].min()
ano_final = df_grao["Year"].max()

prod_inicial = df_grao[df_grao["Year"] == ano_inicial]["Production"].sum()
prod_final = df_grao[df_grao["Year"] == ano_final]["Production"].sum()

if prod_inicial > 0:
    delta_prod = ((prod_final - prod_inicial) / prod_inicial) * 100
    tendencia = "crescimento" if delta_prod > 0 else "queda"
else:
    delta_prod = 0
    tendencia = "estabilidade"

st.markdown(f"""
- **Tendência Geral do Grão:** Observando o período de **{ano_inicial}** a **{ano_final}**, o cultivo de **{grao_escolhido}** apresentou uma tendência global de **{tendencia}** na produção acumulada (considerando todos os municípios), com uma variação aproximada de **{delta_prod:.1f}%**.
""")

# 2. Insight sobre Eficiência (Diferença entre colhida e plantada)
media_perda = df_grao["Dif_Colhida_Plantada"].mean()
if media_perda < -500:
    st.markdown("- **Eficiência de Colheita:** Os dados indicam uma diferença considerável entre a área plantada e a colhida em alguns períodos, sugerindo possíveis perdas significativas (quebras de safra) ou problemas climáticos na região.")
else:
    st.markdown("- **Eficiência de Colheita:** A relação entre área plantada e colhida manteve-se próxima, indicando um bom aproveitamento da safra sem perdas catastróficas médias.")

# 3. Insight Específico do Município (Se selecionado)
if tipo_grafico != "Pizza" and municipio:
    # Acha o ano de maior valor para o indicador escolhido
    if not df_grao_municipio.empty:
        max_val = df_grao_municipio[coluna_escolhida].max()
        ano_max = df_grao_municipio[df_grao_municipio[coluna_escolhida] == max_val]["Year"].iloc[0]
        
        st.markdown(f"""
        - **Destaque Local ({municipio}):** Para o indicador **{conteudo_escolhido}**, o pico histórico neste município ocorreu no ano de **{ano_max}**, 
        atingindo o valor de **{max_val:,.2f}**. Isso demonstra o potencial produtivo máximo observado na série histórica.
        """)