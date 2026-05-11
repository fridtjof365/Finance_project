import yfinance as yf
import pandas as pd
from google.cloud import bigquery
import os


tickers = ["HSBA.L", "BARC.L", "LLOY.L"]
print("Loading data...")
raw_data = yf.download(tickers, start="2023-01-01", end="2025-01-01", interval="1wk")

closes = raw_data["Close"]

# Daily returns
returns = closes.pct_change() * 100

# 30-week rolling average
rolling_avg = closes.rolling(window=4).mean()

# Combine into one clean dataframe
combined = pd.DataFrame()

for ticker in closes.columns:
    temp = pd.DataFrame({
        "date": closes.index,
        "ticker": ticker,
        "close": closes[ticker].values,
        "weekly_return_pct": returns[ticker].values,
        "rolling_4wk_avg": rolling_avg[ticker].values
    })
    combined = pd.concat([combined, temp], ignore_index=True)

# Drop rows with no data
combined = combined.dropna(subset=["close"])

print(combined.head(10))
print(f"\nTotal rows: {len(combined)}")
print(f"\nTickers loaded: {combined['ticker'].unique()}")

# --- BigQuery Load ---
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "credentials.json"

client = bigquery.Client(project="finance-project-495618")

table_id = "finance-project-495618.uk_banking.prices"

job_config = bigquery.LoadJobConfig(
    write_disposition="WRITE_TRUNCATE",
    schema=[
        bigquery.SchemaField("date", "TIMESTAMP"),
        bigquery.SchemaField("ticker", "STRING"),
        bigquery.SchemaField("close", "FLOAT"),
        bigquery.SchemaField("weekly_return_pct", "FLOAT"),
        bigquery.SchemaField("rolling_4wk_avg", "FLOAT"),
    ]
)

print("\nLoading data into BigQuery...")
job = client.load_table_from_dataframe(combined, table_id, job_config=job_config)
job.result()

table = client.get_table(table_id)
print(f"Loaded {table.num_rows} rows into {table_id}")