import pandas as pd
from data_loader import load_datasets

def perform_eda(df, name):
    print("\n" + "=" * 70)
    print(f"{name} DATASET")
    print("=" * 70)

    print("\nShape:")
    print(df.shape)

    print("\nData Types:")
    print(df.dtypes)

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

    print("\nSummary Statistics:")
    print(df.describe(include="all"))

    print("\nFirst 5 Rows:")
    print(df.head())


if __name__ == "__main__":

    trader_df, sentiment_df = load_datasets()

    perform_eda(trader_df, "TRADER")
    perform_eda(sentiment_df, "SENTIMENT")