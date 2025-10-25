import base64, io, pandas as pd
def df_to_csv_download(df: pd.DataFrame, filename="data.csv"):
    return df.to_csv(index=False).encode()
def fig_to_png_bytes(fig):
    # requires kaleido (plotly engine) — we avoid extra dep, so fallback to None
    return None
