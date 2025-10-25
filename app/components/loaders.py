import pandas as pd, pathlib as _p

def csv(path: str) -> pd.DataFrame:
    p = _p.Path(path)
    if not p.exists(): raise FileNotFoundError(path)
    df = pd.read_csv(p)
    for col in df.columns:
        if "date" in col:
            try: df[col] = pd.to_datetime(df[col])
            except: pass
    return df
