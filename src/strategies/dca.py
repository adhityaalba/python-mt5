# Using mt5 from connector instance instead of direct import to avoid NoneType issues
from .base import BaseStrategy

class DCAStrategy(BaseStrategy):
    def run(self):
        if not self.config.DCA_SETTINGS["enabled"]:
            self.log("DCA Strategy is disabled in config.")
            return

        self.log("Running DCA Strategy check...")
        
        symbol = self.config.SYMBOL
        tick = self.connector.get_tick(symbol)
        if not tick:
            return

        # Simplified DCA logic: 
        # 1. Check if we have open positions for this strategy (using Magic Number)
        # 2. If no positions, open the first one.
        # 3. If positions exist, check if price dropped enough to add another "layer".
        
        positions = self.connector.mt5.positions_get(symbol=symbol)
        if not positions:
            self.log(f"No positions found for {symbol}. Opening first DCA order.")
            if not self.config.DRY_RUN:
                self.connector.place_order(
                    symbol=symbol,
                    order_type=self.connector.mt5.ORDER_TYPE_BUY,
                    lot=self.config.DCA_SETTINGS["lot_size"],
                    comment="DCA First Order"
                )
            else:
                self.log(f"[DRY RUN] Would place BUY order for {symbol}")
        else:
            self.log(f"Found {len(positions)} positions. Checking for next DCA level...")
            # Logic for adding layers would go here
            # Calculate distance from last order, apply multiplier, etc.
            pass
