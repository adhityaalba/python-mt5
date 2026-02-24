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
    
    # Strategy settings (Example defaults, can be moved to separate config or enhanced)
    DCA_SETTINGS = {
        "enabled": True,
        "lot_size": 0.01,
        "step_pips": 50,
        "multiplier": 1.5,
        "take_profit_pips": 30
    }
    
    GRID_SETTINGS = {
        "enabled": True,
        "lot_size": 0.01,
        "grid_step_pips": 20,
        "levels": 10,
        "take_profit_pips": 20
    }

def get_config():
    return Config()
