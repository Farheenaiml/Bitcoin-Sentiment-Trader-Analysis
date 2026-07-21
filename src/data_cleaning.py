import pandas as pd
from data_loader import load_datasets


def clean_data():
    trader_df, sentiment_df = load_datasets()

    # Convert trader timestamp to datetime
    trader_df["Timestamp"] = pd.to_datetime(
        trader_df["Timestamp"], unit="ms", errors="coerce"
    )

    # Create a date column for merging
    trader_df["date"] = trader_df["Timestamp"].dt.date

    # Convert sentiment date
    sentiment_df["date"] = pd.to_datetime(sentiment_df["date"]).dt.date

    print("=" * 60)
    print("TRADER DATE RANGE")
    print("=" * 60)
    print(trader_df["date"].min())
    print(trader_df["date"].max())

    print("\n")

    print("=" * 60)
    print("SENTIMENT DATE RANGE")
    print("=" * 60)
    print(sentiment_df["date"].min())
    print(sentiment_df["date"].max())

    return trader_df, sentiment_df


if __name__ == "__main__":
    clean_data()