#############################
# Imports
#############################

import streamlit
import pandas
import plotly.express as px

#############################
# Funções
#############################

def formatar_moeda(valor):
    return (
        f"R$ {valor:,.2f}"
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )

#############################
# Configuração da Página
#############################

streamlit.set_page_config(
    page_title="Financial Insights Dashboard",
    page_icon="📊",
    layout="wide"
)

streamlit.title("📊 Financial Insights Dashboard")

streamlit.write(
    "Análise inteligente de transações financeiras."
)

#############################
# Leitura dos Dados
#############################

transacoes = pandas.read_csv("data/transacoes.csv")

streamlit.dataframe(transacoes)

#############################
# Filtros
#############################

coluna_filtro1, coluna_filtro2 = streamlit.columns(2)

with coluna_filtro1:
    cidade = streamlit.selectbox(
        "Cidade",
        ["Todas"] + sorted(transacoes["Cidade"].unique().tolist())
    )

with coluna_filtro2:
    pagamento = streamlit.selectbox(
        "Meio de Pagamento",
        ["Todos"] + sorted(transacoes["MeioPagamento"].unique().tolist())
    )

#############################
# Aplicação dos Filtros
#############################

transacoes_filtradas = transacoes.copy()

if cidade != "Todas":
    transacoes_filtradas = transacoes_filtradas[
        transacoes_filtradas["Cidade"] == cidade
    ]

if pagamento != "Todos":
    transacoes_filtradas = transacoes_filtradas[
        transacoes_filtradas["MeioPagamento"] == pagamento
    ]

#############################
# KPIs
#############################

##### Valor Total Movimentado

valor_total = transacoes_filtradas["Valor"].sum()
valor_total_formatado = formatar_moeda(valor_total)

##### Quantidade de Transações
quantidade_transacoes = transacoes_filtradas["ID"].count()

##### Valor Médio Gasto por Clientes
ticket_medio = transacoes_filtradas["Valor"].mean()
ticket_medio_formatado = formatar_moeda(ticket_medio)

##### Maior Compra Diária

maior_compra = transacoes_filtradas["Valor"].max()
maior_compra_formatado = formatar_moeda(maior_compra)

#############################
# Exibição das KPIs
#############################

coluna1, coluna2, coluna3, coluna4 = streamlit.columns(4)

with coluna1: streamlit.metric(
    label="Valor Total Movimentado",
    value=valor_total_formatado
)

with coluna2: streamlit.metric(
    label="Quantidade de Transações",
    value=quantidade_transacoes
)

with coluna3: streamlit.metric(
    label="Ticket Médio",
    value=ticket_medio_formatado
)

with coluna4: streamlit.metric(
    label="Maior Compra",
    value=maior_compra_formatado
)

#############################
# Gráficos
#############################

##### Vendas por Cidades

vendas_por_cidade = transacoes_filtradas.groupby("Cidade")["Valor"].sum().reset_index()


grafico_cidades = px.bar(
    vendas_por_cidade,
    x="Cidade",
    y="Valor",
    title="Vendas por Cidade"
)


##### Meios de Pagamento

vendas_por_pagamento = (
    transacoes_filtradas
    .groupby("MeioPagamento")["Valor"]
    .sum()
    .reset_index()
)

grafico_pagamentos = px.pie(
    vendas_por_pagamento,
    names="MeioPagamento",
    values="Valor",
    title="Meios de Pagamento",
    hole=0.5
)


#############################
# Organização dos Gráficos
#############################

coluna_grafico1, coluna_grafico2 = streamlit.columns(2)

with coluna_grafico1:
    streamlit.plotly_chart(
        grafico_cidades,
        use_container_width=True
        )

with coluna_grafico2:
    streamlit.plotly_chart(
        grafico_pagamentos,
        use_container_width=True
        )