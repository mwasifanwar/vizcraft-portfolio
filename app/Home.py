import streamlit as st
from app.components.layouts import header

st.set_page_config(page_title="VizCraft Portfolio", layout="wide")
header("VizCraft Portfolio", "15 production-ready visualizations with Plotly + Streamlit")
st.markdown("""
Use the sidebar to browse. Each page:
- loads a tiny demo dataset,
- renders a polished chart,
- offers tips to adapt it to your data.

Pro tip: replace `data/*.csv` with your files and the charts will update.
""")
