import pandas as pd
from datetime import datetime
import logging
from src.mt5_connector import mt5

logger = logging.getLogger(__name__)

class Backtester:
    def __init__(self, connector, config):
        self.connector = connector
        self.config = config
        self.balance = 10000.0 # Starting balance
        self.equity = 10000.0
        self.positions = []
        self.history = []
        self.report_data = []

    def run(self):
        symbol = self.config.SYMBOL
        start_date = datetime.strptime(self.config.BACKTEST_START_DATE, "%Y-%m-%d")
        
        if self.config.BACKTEST_END_DATE:
            end_date = datetime.strptime(self.config.BACKTEST_END_DATE, "%Y-%m-%d")
        else:
            end_date = datetime.now()

        logger.info(f"Starting backtest for {symbol} from {start_date} to {end_date}")

        # Get daily data for DCA simulation
        rates = mt5.copy_rates_range(symbol, mt5.TIMEFRAME_D1, start_date, end_date)
        
        if rates is None or len(rates) == 0:
            logger.error("Failed to get historical data for backtest.")
            return

        df = pd.DataFrame(rates)
        df['time'] = pd.to_datetime(df['time'], unit='s')

        last_purchase_date = None

        for i, row in df.iterrows():
            current_price = row['close']
            current_time = row['time']

            # DCA Logic: Buy every X days
            if last_purchase_date is None or (current_time - last_purchase_date).days >= self.config.DCA_SETTINGS["interval_days"]:
                lot = self.config.DCA_SETTINGS["lot_size"]
                self.open_position(current_time, "BUY", lot, current_price)
                last_purchase_date = current_time

            # Update Equity and check for TP (Very simplified)
            self.update_positions(current_time, current_price)
            
            # Record for reporting
            self.report_data.append({
                "time": current_time,
                "price": current_price,
                "balance": self.balance,
                "equity": self.equity,
                "open_positions": len(self.positions)
            })

        self.save_report()

    def open_position(self, time, type, lot, price):
        pos = {
            "open_time": time,
            "type": type,
            "lot": lot,
            "open_price": price,
            "profit": 0
        }
        self.positions.append(pos)
        logger.info(f"Backtest: Opened {type} {lot} lots at {price} on {time}")

    def update_positions(self, time, current_price):
        temp_equity = self.balance
        for pos in self.positions:
            # Profit calculation for Gold (approximate)
            # Contract size for gold is usually 100
            profit = (current_price - pos["open_price"]) * pos["lot"] * 100
            pos["profit"] = profit
            temp_equity += profit
        
        self.equity = temp_equity

    def save_report(self):
        df_report = pd.DataFrame(self.report_data)
        filename = f"backtest_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        df_report.to_csv(filename, index=False)
        logger.info(f"Backtest complete. Report saved to {filename}")
        print(f"\n===== BACKTEST RESULT =====")
        print(f"Final Balance: {self.balance:.2f}")
        print(f"Final Equity: {self.equity:.2f}")
        print(f"Total Trades: {len(self.report_data)}")
        print(f"Report: {filename}")
