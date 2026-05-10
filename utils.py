import pandas as pd

def print_summary(df):
    print("Rows:", len(df))
    print("Columns:", list(df.columns))
    print("Missing values:")
    print(df.isna().sum())

def clean_data(df):
    df = df.copy()

    df["age"] = df["age"].fillna(df["age"].median())
    df["monthly_spend"] = df["monthly_spend"].fillna(df["monthly_spend"].median())

    df["gender"] = df["gender"].str.upper()
    df["contract_type"] = df["contract_type"].str.lower()

    return df
