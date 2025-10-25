import streamlit as st, pandas as pd, plotly.graph_objects as go
from app.components.loaders import csv
from app.components.layouts import header

st.set_page_config(page_title="Sankey Flows", layout="wide")
header("🔀 Sankey — Funnel Flows", "Stage transitions (toy)")

orders = csv("data/ecommerce_orders.csv")
stages = ["Visited","Added to cart","Purchased"]
labels = stages
source = [0,1]  # Visited->Added, Added->Purchased
target = [1,2]
value  = [orders[orders.stage=="Added to cart"].shape[0],
          orders[orders.stage=="Purchased"].shape[0]]

fig = go.Figure(go.Sankey(node=dict(label=labels, pad=20, thickness=16),
                          link=dict(source=source, target=target, value=value)))
fig.update_layout(title="Customer Flow"); st.plotly_chart(fig, use_container_width=True)
