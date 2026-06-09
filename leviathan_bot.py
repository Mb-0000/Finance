import pandas as pd
import numpy as np

def generate_leviathan_signals(df: pd.DataFrame, window: int = 20, entry_zscore: float = 2.0, exit_zscore: float = 0.0) -> pd.DataFrame:
    """
    Leviathan Mean Reversion Bot mathematical logic utilizing Rolling Z-Score structure.
    """
    df['Rolling_Mean'] = df['Close'].rolling(window=window).mean()
    df['Rolling_Std'] = df['Close'].rolling(window=window).std()
    
    # Mathematical Z-Score evaluation
    df['Z_Score'] = (df['Close'] - df['Rolling_Mean']) / df['Rolling_Std']
    
    df['Signal'] = 0
    current_position = 0  # 0: Flat, 1: Long, -1: Short
    positions = []
    
    for i in range(len(df)):
        z = df['Z_Score'].iloc[i]
        if pd.isna(z):
            positions.append(0)
            continue
            
        if current_position == 0:
            if z > entry_zscore:
                current_position = -1  # Overbought environment -> Enter Short
            elif z < -entry_zscore:
                current_position = 1   # Oversold environment -> Enter Long
        else:
            # Trailing back to mean exit filters
            if current_position == 1 and z >= exit_zscore:
                current_position = 0
            elif current_position == -1 and z <= -exit_zscore:
                current_position = 0
                
        positions.append(current_position)
        
    df['Position'] = positions
    df['Signal'] = df['Position'].diff().fillna(0)
    
    return df

if __name__ == "__main__":
    print("Leviathan Mean Reversion algorithmic engine initialized.")