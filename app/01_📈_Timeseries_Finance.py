import streamlit as st, pandas as pd, numpy as np, plotly.express as px
from app.components.layouts import header, kpi_row
from app.components.loaders import csv
from app.components.themes import fig_defaults

st.set_page_config(page_title="Finance Timeseries", layout="wide")
header("📈 Finance — Price, Returns, Volatility", "Clean timeseries with returns & rolling risk")

df = csv("data/finance_prices.csv")
df = df.sort_values("date")
df["ret"] = df["close"].pct_change()
df["vol_5d"] = df["ret"].rolling(5).std() * (252**0.5)

kpi_row([
    ("Last Close", f"{df['close'].iloc[-1]:.2f}", "Latest price"),
    ("5D Vol (annualized)", f"{df['vol_5d'].iloc[-1]:.2%}", "σ(returns) * √252"),
    ("MTD Return", f"{(df['close'].iloc[-1]/df['close'].iloc[0]-1):.2%}", "Simple return")
])

fig = px.line(df, x="date", y="close", title="Close Price")
fig_defaults(fig); st.plotly_chart(fig, use_container_width=True)

c1, c2 = st.columns(2)
with c1:
    fig2 = px.bar(df, x="date", y="ret", title="Daily Returns")
    fig_defaults(fig2); st.plotly_chart(fig2, use_container_width=True)
with c2:
    fig3 = px.line(df, x="date", y="vol_5d", title="Rolling 5-Day Volatility (Annualized)")
    fig_defaults(fig3); st.plotly_chart(fig3, use_container_width=True)

st.download_button("Download data (CSV)", df.to_csv(index=False).encode(), "finance_timeseries.csv")
