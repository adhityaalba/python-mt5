import time
import logging
from config import get_config
from src.mt5_connector import MT5Connector
from src.strategies.dca import DCAStrategy
from src.strategies.grid import GridStrategy

def main():
    config = get_config()
    connector = MT5Connector(config.MT5_LOGIN, config.MT5_PASSWORD, config.MT5_SERVER)

    if not connector.connect():
        print("Could not connect to MT5. Exiting.")
        return

    # Initialize strategies
    if config.BACKTEST_MODE:
        from src.backtester import Backtester
        backtester = Backtester(connector, config)
        backtester.run()
        return

    dca = DCAStrategy(connector, config, "DCA_XAUUSD")
    grid = GridStrategy(connector, config, "Grid_XAUUSD")

    try:
        while True:
            # Strategies run independently according to their enabled status in config
            if config.DCA_SETTINGS.get("enabled"):
                dca.run()
            
            if config.GRID_SETTINGS.get("enabled"):
                grid.run()

            # Sleep to avoid high CPU usage and rapid polling
            time.sleep(5)
    except KeyboardInterrupt:
        print("Bot stopped by user.")
    finally:
        connector.shutdown()

if __name__ == "__main__":
    main()
