import streamlit as st, pandas as pd, plotly.express as px
from app.components.loaders import csv
from app.components.layouts import header
from app.components.themes import fig_defaults

st.set_page_config(page_title="Gantt", layout="wide")
header("📅 Gantt — Project Timeline", "Simple portfolio view")

df = csv("data/projects_gantt.csv")
fig = px.timeline(df, x_start="start", x_end="end", y="task", color="owner", title="Project Plan")
fig.update_yaxes(autorange="reversed")
fig_defaults(fig); st.plotly_chart(fig, use_container_width=True)
