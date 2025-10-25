import streamlit as st, pandas as pd, numpy as np, plotly.express as px
from app.components.layouts import header
from app.components.loaders import csv
from app.components.themes import fig_defaults

st.set_page_config(page_title="Churn Heatmap", layout="wide")
header("🚪 Churn Heatmap", "Stage × Region churn rate spotlight")

df = csv("data/ecommerce_orders.csv")
base = df.groupby(["region","stage"]).size().unstack(fill_value=0)
# fake churn proxy: (Visited but not Purchased) / Visited
visited = base.get("Visited", 1)
purchased = base.get("Purchased", 0)
churn = ((visited - purchased) / visited).replace([np.inf,-np.inf], 0).fillna(0)
fig = px.imshow(churn, text_auto=".2f", aspect="auto", color_continuous_scale="Reds", title="Churn proxy by Region")
fig_defaults(fig); st.plotly_chart(fig, use_container_width=True)
