# 📈 Bitcoin Market Sentiment vs Trader Performance Analysis

## 📌 Project Overview

This project analyzes the relationship between **Bitcoin Market Sentiment (Fear & Greed Index)** and **cryptocurrency trader performance** using historical trading data from Hyperliquid.

The objective is to understand how different market sentiments influence trader profitability, trading behavior, trade size, and overall performance through exploratory data analysis and visualization.

This project was completed as part of the **Primetrade.ai Data Science Internship Assessment**.

---

# 🎯 Problem Statement

Financial markets are heavily influenced by investor psychology. The **Fear & Greed Index** measures overall market sentiment, ranging from fear to greed.

The goal of this project is to answer questions such as:

- Does market sentiment influence trader profitability?
- Which market sentiment leads to higher average profits?
- During which sentiment do traders win more frequently?
- Which cryptocurrencies generate the highest profits?
- Who are the top-performing traders?
- Is there a measurable correlation between market sentiment and trading performance?

---

# 📂 Dataset Description

Two datasets were used:

## 1. Hyperliquid Historical Trader Data

Contains historical cryptocurrency trading records including:

- Trader Account
- Coin
- Closed Profit & Loss (PnL)
- Trade Size
- Execution Price
- Trading Fee
- Timestamp

---

## 2. Bitcoin Fear & Greed Index

Contains daily Bitcoin market sentiment including:

- Fear
- Neutral
- Greed
- Extreme Greed

Both datasets were merged using the trading date to associate each trade with the corresponding market sentiment.

---

# 📁 Project Structure

```
Bitcoin-Sentiment-Trader-Analysis/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── outputs/
│   ├── figures/
│   ├── tables/
│   └── reports/
│
├── src/
│   ├── data_loader.py
│   ├── data_cleaning.py
│   ├── merge_data.py
│   ├── eda.py
│   └── analysis.py
│
├── README.md
├── requirements.txt
└── main.py
```

---

# ⚙️ Methodology

The project follows a complete data analysis pipeline:

### 1. Data Loading

- Loaded both datasets using Pandas.

### 2. Exploratory Data Analysis (EDA)

Performed:

- Dataset inspection
- Missing value analysis
- Duplicate detection
- Data type validation
- Statistical summaries

### 3. Data Cleaning

- Converted timestamps to datetime format
- Created common date columns
- Standardized data formats

### 4. Data Merging

Merged both datasets using the trading date to assign market sentiment to every trade.

### 5. Performance Analysis

Computed:

- Average Closed PnL
- Total Closed PnL
- Median PnL
- Win Rate
- Average Trade Size
- Average Trading Fee

### 6. Data Visualization

Generated multiple visualizations to analyze trader performance under different market sentiments.


# 📊 Visualizations

The project includes:

- Average Closed PnL by Market Sentiment
- Win Rate by Market Sentiment
- Number of Trades by Market Sentiment
- Average Trade Size by Market Sentiment
- Top 10 Most Profitable Coins
- Top 10 Most Profitable Traders
- Closed PnL Distribution (Box Plot)
- Correlation Heatmap


# 🔍 Key Findings

## 1. Market Sentiment Influences Trader Performance

Average trader profitability varies across different market sentiment categories.

- Greed produced the highest average Closed PnL.
- Extreme Greed showed the highest winning percentage.


## 2. Fear Periods Have the Highest Trading Activity

The majority of trades occurred during Fear periods, indicating increased market participation during uncertain conditions.


## 3. Trade Size Changes with Market Sentiment

Traders executed the largest average trade sizes during Extreme Greed, suggesting increased confidence and risk-taking.


## 4. Profits Are Concentrated in a Few Assets

The highest realized profits came from a small number of cryptocurrencies, with some alternative assets outperforming Bitcoin in this dataset.


## 5. Top Traders Generate a Large Share of Total Profit

A small number of trader accounts contributed a significant proportion of the total realized profit.


## 6. Weak Linear Correlation Between Sentiment Index and Profit

The Fear & Greed numerical index showed almost no linear correlation with Closed PnL.

This suggests that while sentiment categories influence trader behavior, profitability depends on multiple interacting market factors rather than the sentiment score alone.

---

# 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- VS Code

# ▶️ How to Run

Clone the repository

```bash
git clone <repository-link>
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the analysis

```bash
python src/analysis.py
```

All visualizations and summary tables will be generated inside the **outputs/** directory.

# 📌 Conclusion

This project demonstrates that cryptocurrency trader behavior changes under different market sentiment conditions.

Although the numerical Fear & Greed Index exhibits only a weak linear relationship with realized profit, sentiment categories reveal meaningful differences in profitability, trading activity, trade size, and win rates.

These findings highlight that market sentiment influences trader decision-making, while overall profitability is driven by multiple market and trading factors.


# 📈 Trading Strategy Recommendations

Based on the analysis, the following trading strategies may help improve decision-making:

- **Capitalize on Greed periods:** Average realized profit was highest during Greed, suggesting favorable market conditions for disciplined profit-taking.

- **Manage risk during Extreme Greed:** Traders executed the largest average trade sizes during Extreme Greed. While win rates were high, larger positions also imply increased exposure to market risk.

- **Prepare for higher activity during Fear:** Fear periods recorded the highest number of trades, indicating increased market participation and volatility. Traders should consider stronger risk management during these conditions.

- **Combine sentiment with additional indicators:** The numerical Fear & Greed Index showed almost no linear correlation with Closed PnL. Market sentiment should therefore be used alongside technical indicators, price action, volume, and risk management techniques rather than as a standalone trading signal.

# 🚀 Future Improvements

Possible extensions include:

- Machine Learning models for profit prediction
- Time-series forecasting of market sentiment
- Interactive dashboard using Streamlit or Power BI
- Risk-adjusted performance metrics
- Coin-specific sentiment analysis
- Real-time market data integration

---

# 👩‍💻 Author

**Farheen Patel**

Final Year Artificial Intelligence and Machine Learning Student

Data Science | Machine Learning | Generative AI