import pandas as pd
import numpy as np

def generate_valkyrie_signals(df: pd.DataFrame, window: int = 20, atr_window: int = 14, risk_multiplier: float = 2.0) -> pd.DataFrame:
    """
    Valkyrie Breakout Strategy engine based on Donchian Channels and ATR volatility.
    """
    # Calculate Donchian Channels
    df['Upper_Channel'] = df['High'].shift(1).rolling(window=window).max()
    df['Lower_Channel'] = df['Low'].shift(1).rolling(window=window).min()
    
    # Calculate ATR (Average True Range) for dynamic stop-loss positioning
    high_low = df['High'] - df['Low']
    high_close = np.abs(df['High'] - df['Close'].shift(1))
    low_close = np.abs(df['Low'] - df['Close'].shift(1))
    ranges = pd.concat([high_low, high_close, low_close], axis=1)
    true_range = ranges.max(axis=1)
    df['ATR'] = true_range.rolling(window=atr_window).mean()
    
    # Signal Generation Pipeline
    df['Signal'] = 0
    df.loc[df['Close'] > df['Upper_Channel'], 'Signal'] = 1   # Long Breakout
    df.loc[df['Close'] < df['Lower_Channel'], 'Signal'] = -1  # Short Breakout
    
    # Dynamic Risk Assessment
    df['Stop_Loss_Distance'] = df['ATR'] * risk_multiplier
    
    return df

if __name__ == "__main__":
    print("Valkyrie Breakout Strategy core engine successfully initialized.")