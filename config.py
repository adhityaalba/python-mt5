import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    # MT5 Connection
    MT5_LOGIN = int(os.getenv("MT5_LOGIN", 0))
    MT5_PASSWORD = os.getenv("MT5_PASSWORD", "")
    MT5_SERVER = os.getenv("MT5_SERVER", "")
    
    # Bot settings
    DRY_RUN = os.getenv("DRY_RUN", "True").lower() == "true"
    SYMBOL = os.getenv("SYMBOL", "XAUUSD")
    
    # Strategy settings
    DCA_SETTINGS = {
        "enabled": os.getenv("DCA_ENABLED", "True").lower() == "true",
        "lot_size": float(os.getenv("DCA_LOT_SIZE", 0.01)),
        "step_pips": int(os.getenv("DCA_STEP_PIPS", 50)),
        "multiplier": float(os.getenv("DCA_MULTIPLIER", 1.5)),
        "take_profit_pips": int(os.getenv("DCA_TP_PIPS", 30)),
        "interval_days": int(os.getenv("DCA_INTERVAL_DAYS", 7)) # Weekly by default
    }
    
    GRID_SETTINGS = {
        "enabled": os.getenv("GRID_ENABLED", "True").lower() == "true",
        "lot_size": float(os.getenv("GRID_LOT_SIZE", 0.01)),
        "grid_step_pips": int(os.getenv("GRID_STEP_PIPS", 20)),
        "levels": int(os.getenv("GRID_LEVELS", 10)),
        "take_profit_pips": int(os.getenv("GRID_TP_PIPS", 20))
    }

    # Backtest settings
    BACKTEST_MODE = os.getenv("BACKTEST_MODE", "False").lower() == "true"
    BACKTEST_START_DATE = os.getenv("BACKTEST_START_DATE", "2025-12-25")
    BACKTEST_END_DATE = os.getenv("BACKTEST_END_DATE", "") # Empty means current time

def get_config():
    return Config()
