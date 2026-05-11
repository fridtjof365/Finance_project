UK Banking Sector Dashboard

A data pipeline and interactive dashboard(https://datastudio.google.com/reporting/25eda392-9d22-41a4-b151-36e95ca54114) analysing the share price performance of three major UK banks  Barclays (BARC.L), HSBC (HSBA.L), and Lloyds (LLOY.L)  built over a single weekend as part of my application for the Griffin Finance Data Analyst Industrial Placement.

What this project answers

Which of the three major UK banks performed best between 2023 and 2025, and how did their volatility and weekly returns compare over that period?

How it works

Data source: Live historical data pulled from Yahoo Finance using the yfinance Python library no static CSV files, real market data.
Pipeline: A Python script cleans and structures the raw data into a long-format dataframe with weekly closing prices, weekly return percentages, and 4-week rolling averages per ticker. This is then loaded directly into Google BigQuery using the google-cloud-bigquery library.
Data warehouse: Google BigQuery hosts the uk_banking.prices table containing 315 rows across three tickers. Five SQL queries sit on top of the raw table to surface specific insights  price trends, monthly averages, volatility comparisons, extreme weekly movements, and rolling average vs actual price.
Dashboard: Built in Looker Studio connected directly to BigQuery. Two pages, an Overview page with sector-wide comparisons and a Deep Dive page with an interactive ticker dropdown allowing per-bank analysis.

Key findings

HSBC (HSBA.L) maintained the highest share price throughout the period, trading consistently above 600p by end of 2024
Barclays (BARC.L) showed the strongest growth trajectory, recovering significantly from its 2023 lows
Lloyds (LLOY.L) was the most stable of the three with the lowest volatility in weekly returns
The most significant weekly drops across all three banks clustered around the same periods, suggesting macro-economic events rather than company-specific issues

Hardest problem I solved

Authenticating Python with Google BigQuery using a service account credentials file. The pipeline initially returned a 403 Forbidden error despite the service account existing. The issue was insufficient IAM permissions. I diagnosed it by reading the error response carefully, identified that bigquery.jobs.create permission was missing, and resolved it by assigning the correct roles in Google Cloud IAM. I also used AI-generated code to scaffold the BigQuery loading function, then had to modify it after identifying that the date column needed explicit TIMESTAMP typing to load correctly.

What I would build next

With more time I would add further drill-down capability to extract deeper insights from the data, breaking performance down by quarter, adding more UK banking sector tickers for a broader comparison, and building a forecasting layer using historical returns to model potential future price movements. I would also automate the pipeline to refresh weekly so the dashboard always reflects current market data.

Tech stack

Python 3.11 — data extraction and pipeline
yfinance — Yahoo Finance API wrapper
Pandas — data cleaning and transformation
Google BigQuery — data warehouse
Google Looker Studio — dashboard and visualisation
Google Cloud IAM — authentication and credentials
