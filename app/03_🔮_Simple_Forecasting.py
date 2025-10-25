import streamlit as st, pandas as pd, numpy as np, plotly.express as px
from app.components.loaders import csv
from app.components.themes import fig_defaults
from app.components.layouts import header

st.set_page_config(page_title="Forecasting", layout="wide")
header("🔮 Simple Forecasting", "Naive + moving average baselines with uncertainty bands")

df = csv("data/finance_prices.csv").sort_values("date")
df["ret"] = df["close"].pct_change()
h = st.slider("Forecast horizon (days)", 3, 14, 7)

# Baselines
last = df["close"].iloc[-1]
naive = [last]*h
ma = df["close"].rolling(3).mean().iloc[-1]
ma_fore = [ma]*h

# Uncertainty: use recent return std
sigma = df["ret"].dropna().tail(10).std()
paths = []
for i in range(200):
    price = last
    series=[]
    for t in range(h):
        price *= (1+np.random.normal(0, sigma))
        series.append(price)
    paths.append(series)
low = np.percentile(paths, 10, axis=0); high = np.percentile(paths, 90, axis=0)
future_dates = pd.date_range(df["date"].iloc[-1] + pd.Timedelta(days=1), periods=h, freq="D")

fore = pd.DataFrame({"date":future_dates, "naive":naive, "ma3":ma_fore, "p10":low, "p90":high})
fig = px.line(df, x="date", y="close", title="Baseline Forecasts with 10–90% Band")
fig.add_traces(px.line(fore, x="date", y=["naive","ma3"]).data)
fig.add_traces(px.area(fore, x="date", y="p90").update_traces(name="P90", line=dict(width=0)).data)
fig.add_traces(px.area(fore, x="date", y="p10").update_traces(name="P10", line=dict(width=0)).data)
fig_defaults(fig); st.plotly_chart(fig, use_container_width=True)
