import pandas as pd
from utils import clean_data, print_summary

DATA_PATH = "C:/Users/someone/Desktop/retail-churn-starter/data.csv"

def main():
    print("Starting retail churn analysis...")
    df = pd.read_csv(DATA_PATH)

    print_summary(df)

    cleaned = clean_data(df)
    cleaned.to_csv("outputs/cleaned_customers.csv", index=False)

    churn_rate = cleaned["churn"].mean()
    print(f"Churn rate: {churn_rate:.2%}")
    print("Done.")

if __name__ == "__main__":
    main()
