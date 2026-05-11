import pandas as pd
from pathlib import Path

DATA_PATH = Path("data/raw/data.csv")
CLEANING_PATH = Path("src/data_cleaning.py")
OUTPUT_PATH = Path("data/processed/cleaned_customers.csv")
from data_cleaning import clean_data, print_summary

def main():
    print("Starting retail churn analysis...")
    df = pd.read_csv(DATA_PATH)

    print_summary(df)

    cleaned = clean_data(df)
    cleaned.to_csv(OUTPUT_PATH, index=False)

    churn_rate = cleaned["churn"].mean()
    print(f"Churn rate: {churn_rate:.2%}")
    print("Done.")

if __name__ == "__main__":
    main()
