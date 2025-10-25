import streamlit as st, plotly.express as px
from app.components.loaders import csv
from app.components.layouts import header
from app.components.themes import fig_defaults

st.set_page_config(page_title="Geo Sales", layout="wide")
header("🗺️ Geo Sales Map", "Bubble map by country")

df = csv("data/geo_sales.csv")
fig = px.scatter_geo(df, lat="lat", lon="lon", size="sales", color="sales",
                     hover_name="country", projection="natural earth",
                     title="Sales by Country")
fig_defaults(fig); st.plotly_chart(fig, use_container_width=True)
