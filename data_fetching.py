import yfinance as yf
import pandas as pd
import numpy as np

def fetch_historical_data(ticker: str, start_date: str, end_date: str, interval: str = "1d") -> pd.DataFrame:
    """
    Fetches historical market data from Yahoo Finance and calculates basic features.
    """
    print(f"Fetching data for {ticker} from {start_date} to {end_date}...")
    df = yf.download(ticker, start=start_date, end=end_date, interval=interval)
    
    if df.empty:
        raise ValueError(f"No data found for ticker {ticker}")
        
    # Clean column names if necessary (handles multi-index output in newer yfinance versions)
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.droplevel(1)
        
    # Feature Engineering
    df['Returns'] = df['Close'].pct_change()
    df['Log_Returns'] = np.log(df['Close'] / df['Close'].shift(1))
    df['Daily_Volatility'] = df['Returns'].rolling(window=20).std()
    
    return df.dropna()

if __name__ == "__main__":
    # Example usage: Download EUR/USD data for strategy backtesting
    try:
        data = fetch_historical_data("EURUSD=X", "2024-01-01", "2026-01-01")
        data.to_csv("research-and-analysis/eurusd_clean.csv")
        print("Data successfully fetched and saved to research-and-analysis/eurusd_clean.csv")
    except Exception as e:
        print(f"An error occurred: {e}")