import streamlit as st, pandas as pd, numpy as np, plotly.express as px
from app.components.layouts import header, kpi_row
from app.components.loaders import csv
from app.components.themes import fig_defaults

st.set_page_config(page_title="Executive Dashboard", layout="wide")
header("🧩 Executive KPI Dashboard", "Compact overview across domains")

fin = csv("data/finance_prices.csv").sort_values("date")
hc  = csv("data/healthcare_daily.csv").sort_values("date")
eco = csv("data/ecommerce_orders.csv")

mtm = fin["close"].iloc[-1]/fin["close"].iloc[0]-1
admit = hc["admissions"].iloc[-1]
bedu = hc["bed_utilization"].iloc[-1]
aov = eco["amount"].mean()

kpi_row([
    ("MTM Return", f"{mtm:.2%}", "Finance"),
    ("Admissions (last day)", str(admit), "Healthcare"),
    ("Bed Utilization", f"{bedu:.0%}", "Healthcare"),
    ("Avg Order Value", f"${aov:.2f}", "E-com")
])

c1,c2,c3 = st.columns([2,2,2])
with c1:
    fig = px.line(fin, x="date", y="close", title="Price")
    fig_defaults(fig); st.plotly_chart(fig, use_container_width=True)
with c2:
    fig2 = px.bar(hc, x="date", y="admissions", title="Admissions")
    fig_defaults(fig2); st.plotly_chart(fig2, use_container_width=True)
with c3:
    fig3 = px.histogram(eco, x="amount", nbins=10, title="Order Amounts")
    fig_defaults(fig3); st.plotly_chart(fig3, use_container_width=True)
