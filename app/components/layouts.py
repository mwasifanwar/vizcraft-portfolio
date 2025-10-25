import streamlit as st

def header(title, subtitle=None):
    st.title(title)
    if subtitle: st.caption(subtitle)

def kpi_row(items):
    cols = st.columns(len(items))
    for c,(label,val,helptext) in zip(cols, items):
        with c:
            st.metric(label, val, help=helptext)
