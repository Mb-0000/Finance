import MetaTrader5 as mt5
import pandas as pd

def initialize_mt5(login: int, server: str, password: str) -> bool:
    """Initializes and logs into the MetaTrader 5 terminal environment."""
    if not mt5.initialize():
        print("MetaTrader5 initialization failed. Error code:", mt5.last_error())
        return False
        
    authorized = mt5.login(login, password=password, server=server)
    if authorized:
        print("Successfully integrated and connected to MT5 Terminal.")
        return True
    else:
        print(f"Authentication failed. Error info: {mt5.last_error()}")
        return False

def execute_market_order(symbol: str, order_type: int, volume: float, sl: float = 0.0, tp: float = 0.0):
    """Sends a trade execution order packet to the active MT5 terminal."""
    tick = mt5.symbol_info_tick(symbol)
    price = tick.ask if order_type == mt5.ORDER_TYPE_BUY else tick.bid
    
    trade_request = {
        "action": mt5.TRADE_ACTION_DEAL,
        "symbol": symbol,
        "volume": volume,
        "type": order_type,
        "price": price,
        "sl": sl,
        "tp": tp,
        "deviation": 15,
        "magic": 998877,
        "comment": "Automated Production Pipeline Execution",
        "type_time": mt5.ORDER_TIME_GTC,
        "type_filling": mt5.ORDER_FILLING_IOC,
    }
    
    result = mt5.order_send(trade_request)
    if result.retcode != mt5.TRADE_RETCODE_DONE:
        print(f"Execution rejected by broker. Code: {result.retcode}")
    else:
        print(f"Deal successfully completed. Order Ticket Reference: {result.order}")
    return result

if __name__ == "__main__":
    print("MetaTrader 5 Infrastructure Execution Pipeline Interface Ready.")