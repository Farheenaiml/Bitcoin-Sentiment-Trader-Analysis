import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "raw"

# File paths
TRADER_DATA = DATA_DIR / "historical_data.csv"
SENTIMENT_DATA = DATA_DIR / "fear_greed_index.csv"


def load_datasets():
    """
    Load trader and sentiment datasets.

    Returns:
        trader_df (pd.DataFrame): Historical trading data
        sentiment_df (pd.DataFrame): Bitcoin Fear & Greed data
    """

    try:
        trader_df = pd.read_csv(TRADER_DATA)
        sentiment_df = pd.read_csv(SENTIMENT_DATA)

        print("Datasets loaded successfully!\n")

        return trader_df, sentiment_df

    except FileNotFoundError as e:
        print(f"Error: {e}")
        return None, None


if __name__ == "__main__":

    trader_df, sentiment_df = load_datasets()

    print("=" * 60)
    print("TRADER DATASET")
    print("=" * 60)
    print(trader_df.head())

    print("\nShape:", trader_df.shape)
    print("\nColumns:")
    print(trader_df.columns.tolist())

    print("\n")

    print("=" * 60)
    print("SENTIMENT DATASET")
    print("=" * 60)
    print(sentiment_df.head())

    print("\nShape:", sentiment_df.shape)
    print("\nColumns:")
    print(sentiment_df.columns.tolist())