import pandas as pd
import plotly.express as px
import streamlit as st

def rd1_question_9(df):
    df_grouped = df[["id", "seller_type"]].groupby("seller_type")

    df_grouped = df_grouped.count().reset_index()

    df_grouped = df_grouped.rename(columns={"id": "count"})

    fig = px.bar(
        df_grouped,
        x="seller_type",
        y="count",
        labels={"seller_type": "Seller Type", "count": "Quantity"},
        color="seller_type",
        text="count",
    )

    fig.update_traces(textposition="outside")

    st.plotly_chart(fig, use_container_width=True)

    return None

def rd1_question_13(df):
    df_grouped = (
        df.groupby("owner")
        .agg(qty=pd.NamedAgg("id", "count"))
        .sort_values("qty")
        .reset_index()
    )

    fig = px.bar(
        df_grouped,
        x="owner",
        y="qty",
        labels={"owner": "Owner Types", "qty": "Quantity"},
        color="owner",
        text="qty",
    )

    fig.update_traces(textposition="outside")

    st.plotly_chart(fig, use_container_width=True)

    return None

def rd1_question_14(df):
    st.text("As we can see, bikes with high kilometer have cheapier prices")

    fig = px.scatter(
        df,
        x="km_driven",
        y="selling_price",
        labels={"km_driven": "Kilometers", "selling_price": "Selling Price"},
    )

    st.plotly_chart(fig, use_container_width=True)

    return None

def rd2_question_1(df):
    """
    Análise se as motos com um único dono são mais caras em média que as outras motos
    """
    # Calculando o preço médio por tipo de proprietário
    df_grouped = (
        df.groupby("owner")
        .agg(avg_price=pd.NamedAgg("selling_price", "mean"))
        .reset_index()
    )

    # Criando o gráfico
    fig = px.bar(
        df_grouped,
        x="owner",
        y="avg_price",
        labels={"owner": "Owner Types", "avg_price": "Average Price"},
        color="owner",
        text="avg_price",
    )

    fig.update_traces(textposition="outside")

    st.plotly_chart(fig, use_container_width=True)

    return None