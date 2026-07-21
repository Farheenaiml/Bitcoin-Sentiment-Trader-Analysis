import pandas as pd
from pathlib import Path
from data_cleaning import clean_data

# Output directory
BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

def merge_datasets():
    trader_df, sentiment_df = clean_data()

    # Merge on date
    merged_df = trader_df.merge(
        sentiment_df[["date", "classification", "value"]],
        on="date",
        how="left"
    )

    print("=" * 60)
    print("MERGED DATASET")
    print("=" * 60)

    print("Shape:", merged_df.shape)

    print("\nMissing Sentiment Values:")
    print(merged_df["classification"].isnull().sum())

    # Keep only rows with sentiment available
    merged_df = merged_df.dropna(subset=["classification"])

    print("\nShape after dropping missing sentiment:")
    print(merged_df.shape)

    # Save processed data
    output_file = OUTPUT_DIR / "merged_data.csv"
    merged_df.to_csv(output_file, index=False)

    print(f"\nMerged dataset saved to:\n{output_file}")

    return merged_df


if __name__ == "__main__":
    merge_datasets()