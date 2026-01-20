import pandas as pd

def clean_sales(df):
    df["date"] = pd.to_datetime(df["date"])
    df["product"] = df["product"].str.strip()
    df = df.dropna()
    return df
