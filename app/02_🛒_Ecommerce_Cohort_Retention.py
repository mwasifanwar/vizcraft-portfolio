import streamlit as st, pandas as pd, numpy as np, plotly.express as px
from app.components.layouts import header
from app.components.loaders import csv
from app.components.themes import fig_defaults

st.set_page_config(page_title="Cohorts", layout="wide")
header("🛒 E-commerce — Cohort Retention", "Cohort heatmap of returning customers")

orders = csv("data/ecommerce_orders.csv")
orders["order_month"] = orders["order_date"].dt.to_period("M").dt.to_timestamp()
cohort = orders.groupby(["customer_id"]).agg(first_month=("order_month","min")).reset_index()
orders = orders.merge(cohort, on="customer_id")
orders["cohort_index"] = ((orders["order_month"] - orders["first_month"])/np.timedelta64(1,"M")).round().astype(int)

ret = (orders.groupby(["cohort_month","cohort_index"])
              .agg(users=("customer_id", lambda x: x.nunique()))
              .reset_index())
base = ret[ret["cohort_index"]==0][["cohort_month","users"]].rename(columns={"users":"base"})
ret = ret.merge(base, on="cohort_month")
ret["retention"] = (ret["users"]/ret["base"]).round(3)

pivot = ret.pivot(index="cohort_month", columns="cohort_index", values="retention").fillna(0)
fig = px.imshow(pivot, text_auto=True, aspect="auto", color_continuous_scale="Blues",
                title="Retention by Cohort Month (0 = acquisition month)")
fig_defaults(fig); st.plotly_chart(fig, use_container_width=True)
st.download_button("Download cohort table (CSV)", pivot.reset_index().to_csv(index=False).encode(), "cohort_retention.csv")
