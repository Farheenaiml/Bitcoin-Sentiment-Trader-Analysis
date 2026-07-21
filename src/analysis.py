import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from pathlib import Path

# -----------------------------
# Project Paths
# -----------------------------
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR = BASE_DIR / "outputs"

(OUTPUT_DIR / "figures").mkdir(parents=True, exist_ok=True)
(OUTPUT_DIR / "tables").mkdir(parents=True, exist_ok=True)

# -----------------------------
# Load Data
# -----------------------------
merged_df = pd.read_csv(DATA_DIR / "merged_data.csv")

print("=" * 65)
print("BITCOIN SENTIMENT TRADER ANALYSIS")
print("=" * 65)

print(f"\nTotal Trades          : {len(merged_df):,}")
print(f"Unique Traders        : {merged_df['Account'].nunique()}")
print(f"Unique Coins          : {merged_df['Coin'].nunique()}")

print(f"\nDate Range            : {merged_df['date'].min()}  -->  {merged_df['date'].max()}")

print("\n" + "=" * 65)
print("TRADER PERFORMANCE SUMMARY")
print("=" * 65)

print(f"Average Closed PnL    : {merged_df['Closed PnL'].mean():.2f}")
print(f"Median Closed PnL     : {merged_df['Closed PnL'].median():.2f}")
print(f"Maximum Profit        : {merged_df['Closed PnL'].max():.2f}")
print(f"Maximum Loss          : {merged_df['Closed PnL'].min():.2f}")

print("\n" + "=" * 65)
print("TRADING SUMMARY")
print("=" * 65)

print(f"Average Trade Size ($): {merged_df['Size USD'].mean():.2f}")
print(f"Largest Trade ($)     : {merged_df['Size USD'].max():.2f}")
print(f"Average Fee ($)       : {merged_df['Fee'].mean():.4f}")

print("\n" + "=" * 65)
print("MARKET SENTIMENT")
print("=" * 65)

print(merged_df["classification"].value_counts())

print("\nAverage Fear & Greed Index :", round(merged_df["value"].mean(), 2))

# ==========================================================
# SENTIMENT VS TRADER PERFORMANCE
# ==========================================================

print("\n" + "=" * 65)
print("SENTIMENT VS TRADER PERFORMANCE")
print("=" * 65)

# Create Win/Loss column
merged_df["Win"] = merged_df["Closed PnL"] > 0

summary = (
    merged_df
    .groupby("classification")
    .agg(
        Trades=("Closed PnL", "count"),
        Average_PnL=("Closed PnL", "mean"),
        Median_PnL=("Closed PnL", "median"),
        Total_PnL=("Closed PnL", "sum"),
        Win_Rate=("Win", "mean"),
        Average_Trade_Size=("Size USD", "mean"),
        Average_Fee=("Fee", "mean")
    )
    .reset_index()
)

# Convert win rate to percentage
summary["Win_Rate"] = summary["Win_Rate"] * 100

# Round values
summary = summary.round({
    "Average_PnL": 2,
    "Median_PnL": 2,
    "Total_PnL": 2,
    "Win_Rate": 2,
    "Average_Trade_Size": 2,
    "Average_Fee": 4
})

order = [
    "Extreme Fear",
    "Fear",
    "Neutral",
    "Greed",
    "Extreme Greed"
]

order = {
    "Extreme Fear": 0,
    "Fear": 1,
    "Neutral": 2,
    "Greed": 3,
    "Extreme Greed": 4
}

summary["sort_order"] = summary["classification"].map(order)

summary = summary.sort_values("sort_order")

summary = summary.drop(columns="sort_order")

print(summary)

# Save table
summary.to_csv(
    OUTPUT_DIR / "tables" / "sentiment_performance_summary.csv",
    index=False
)

print("\nSummary table saved successfully!")

# ==========================================================
# VISUALIZATION 1 : Average Closed PnL by Sentiment
# ==========================================================

# Create a copy for plotting
plot_summary = summary.copy()

# Remove rows where Average_PnL is missing (if any)
plot_summary = plot_summary.dropna(subset=["Average_PnL"])

# Convert classification back to normal string
# This removes the empty "Extreme Fear" category
plot_summary["classification"] = plot_summary["classification"].astype(str)

plt.figure(figsize=(10, 6))

ax = sns.barplot(
    data=plot_summary,
    x="classification",
    y="Average_PnL"
)

plt.title(
    "Average Closed PnL by Market Sentiment",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Market Sentiment", fontsize=12)
plt.ylabel("Average Closed PnL ($)", fontsize=12)

# Add labels above bars
for i, value in enumerate(plot_summary["Average_PnL"]):
    ax.text(
        i,
        value + 1,
        f"{value:.2f}",
        ha="center",
        va="bottom",
        fontsize=11,
        fontweight="bold"
    )

plt.grid(axis="y", linestyle="--", alpha=0.3)

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "figures" / "average_pnl_by_sentiment.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ==========================================================
# VISUALIZATION 2 : Win Rate by Market Sentiment
# ==========================================================

plt.figure(figsize=(10, 6))

ax = sns.barplot(
    data=summary,
    x="classification",
    y="Win_Rate"
)

plt.title(
    "Win Rate by Market Sentiment",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Market Sentiment", fontsize=12)
plt.ylabel("Win Rate (%)", fontsize=12)

# Add value labels
for i, value in enumerate(summary["Win_Rate"]):
    ax.text(
        i,
        value + 0.5,
        f"{value:.2f}%",
        ha="center",
        va="bottom",
        fontsize=11,
        fontweight="bold"
    )

plt.grid(axis="y", linestyle="--", alpha=0.3)

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "figures" / "win_rate_by_sentiment.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ==========================================================
# VISUALIZATION 3 : Number of Trades by Market Sentiment
# ==========================================================

plt.figure(figsize=(10, 6))

ax = sns.barplot(
    data=summary,
    x="classification",
    y="Trades"
)

plt.title(
    "Number of Trades by Market Sentiment",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Market Sentiment", fontsize=12)
plt.ylabel("Number of Trades", fontsize=12)

# Add labels
for i, value in enumerate(summary["Trades"]):
    ax.text(
        i,
        value + 1500,
        f"{value:,}",
        ha="center",
        va="bottom",
        fontsize=11,
        fontweight="bold"
    )

plt.grid(axis="y", linestyle="--", alpha=0.3)

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "figures" / "trade_count_by_sentiment.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ==========================================================
# VISUALIZATION 4 : Average Trade Size by Market Sentiment
# ==========================================================

plt.figure(figsize=(10, 6))

ax = sns.barplot(
    data=summary,
    x="classification",
    y="Average_Trade_Size"
)

plt.title(
    "Average Trade Size by Market Sentiment",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Market Sentiment", fontsize=12)
plt.ylabel("Average Trade Size (USD)", fontsize=12)

# Add value labels
# Add value labels
offset = summary["Average_Trade_Size"].max() * 0.02

for i, value in enumerate(summary["Average_Trade_Size"]):
    ax.text(
        i,
        value + offset,
        f"${value:,.0f}",
        ha="center",
        va="bottom",
        fontsize=11,
        fontweight="bold"
    )

plt.grid(axis="y", linestyle="--", alpha=0.3)

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "figures" / "average_trade_size_by_sentiment.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ==========================================================
# VISUALIZATION 5 : Top 10 Most Profitable Coins
# ==========================================================

# Group by coin
coin_summary = (
    merged_df.groupby("Coin")
    .agg(
        Total_PnL=("Closed PnL", "sum"),
        Average_PnL=("Closed PnL", "mean"),
        Trades=("Coin", "count")
    )
    .reset_index()
)

# Top 10 coins by total profit
top_coins = (
    coin_summary
    .sort_values("Total_PnL", ascending=False)
    .head(10)
)

# Save table
top_coins.to_csv(
    OUTPUT_DIR / "tables" / "top_10_profitable_coins.csv",
    index=False
)

plt.figure(figsize=(12, 7))

ax = sns.barplot(
    data=top_coins,
    x="Total_PnL",
    y="Coin"
)

plt.title(
    "Top 10 Most Profitable Coins",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Total Realized Profit (USD)", fontsize=12)
plt.ylabel("Coin", fontsize=12)

# Add value labels
offset = top_coins["Total_PnL"].max() * 0.01

for i, value in enumerate(top_coins["Total_PnL"]):
    ax.text(
        value + offset,
        i,
        f"${value:,.0f}",
        va="center",
        fontsize=10,
        fontweight="bold"
    )

plt.grid(axis="x", linestyle="--", alpha=0.3)

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "figures" / "top_10_profitable_coins.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ==========================================================
# VISUALIZATION 6 : Top 10 Most Profitable Traders
# ==========================================================

trader_summary = (
    merged_df.groupby("Account")
    .agg(
        Total_PnL=("Closed PnL", "sum"),
        Average_PnL=("Closed PnL", "mean"),
        Trades=("Account", "count")
    )
    .reset_index()
)

top_traders = (
    trader_summary
    .sort_values("Total_PnL", ascending=False)
    .head(10)
)

# Save table
top_traders.to_csv(
    OUTPUT_DIR / "tables" / "top_10_traders.csv",
    index=False
)

plt.figure(figsize=(12, 7))

ax = sns.barplot(
    data=top_traders,
    x="Total_PnL",
    y="Account"
)

plt.title(
    "Top 10 Most Profitable Traders",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Total Closed PnL (USD)", fontsize=12)
plt.ylabel("Trader Account", fontsize=12)

offset = top_traders["Total_PnL"].max() * 0.01

for i, value in enumerate(top_traders["Total_PnL"]):
    ax.text(
        value + offset,
        i,
        f"${value:,.0f}",
        va="center",
        fontsize=10,
        fontweight="bold"
    )

plt.grid(axis="x", linestyle="--", alpha=0.3)

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "figures" / "top_10_traders.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ==========================================================
# VISUALIZATION 7 : Closed PnL Distribution by Market Sentiment
# ==========================================================

plt.figure(figsize=(12, 7))

sns.boxplot(
    data=merged_df,
    x="classification",
    y="Closed PnL",
    showfliers=False
)

plt.title(
    "Closed PnL Distribution by Market Sentiment",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Market Sentiment", fontsize=12)
plt.ylabel("Closed PnL (USD)", fontsize=12)

plt.grid(axis="y", linestyle="--", alpha=0.3)

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "figures" / "pnl_distribution_by_sentiment.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ==========================================================
# VISUALIZATION 8 : Correlation Heatmap
# ==========================================================

correlation_data = merged_df[
    [
        "Closed PnL",
        "Size USD",
        "Fee",
        "Execution Price",
        "value"
    ]
].corr()

plt.figure(figsize=(8, 6))

sns.heatmap(
    correlation_data,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)

plt.title(
    "Correlation Heatmap of Numerical Features",
    fontsize=16,
    fontweight="bold"
)

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "figures" / "correlation_heatmap.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()