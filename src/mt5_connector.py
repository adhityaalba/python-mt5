try:
    import MetaTrader5 as mt5
    MT5_AVAILABLE = True
except ImportError:
    mt5 = None
    MT5_AVAILABLE = False
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class MT5Connector:
    def __init__(self, login, password, server):
        self.login = login
        self.password = password
        self.server = server

    def connect(self):
        if not MT5_AVAILABLE:
            logger.error("MetaTrader5 library is NOT available on this OS (Windows only).")
            logger.info("Bot will continue in limited mode (DRY_RUN logic only).")
            return False

        if not mt5.initialize():
            logger.error(f"initialize() failed, error code = {mt5.last_error()}")
            return False

        authorized = mt5.login(self.login, password=self.password, server=self.server)
        if authorized:
            logger.info(f"Successfully logged in to account #{self.login}")
            return True
        else:
            logger.error(f"Failed to login at account #{self.login}, error code: {mt5.last_error()}")
            mt5.shutdown()
            return False

    def shutdown(self):
        if MT5_AVAILABLE:
            mt5.shutdown()
        logger.info("MT5 connection closed.")

    def get_symbol_info(self, symbol):
        if not MT5_AVAILABLE:
            return None
        info = mt5.symbol_info(symbol)
        if info is None:
            logger.error(f"Symbol {symbol} not found.")
        return info

    def get_tick(self, symbol):
        if not MT5_AVAILABLE:
            # Return a dummy tick for testing on Mac if needed, or None
            return None
        tick = mt5.symbol_info_tick(symbol)
        if tick is None:
            logger.error(f"Failed to get tick for {symbol}")
        return tick

    def place_order(self, symbol, order_type, lot, price=None, sl=None, tp=None, comment=""):
        # Basic order placement logic
        # order_type: mt5.ORDER_TYPE_BUY, mt5.ORDER_TYPE_SELL, etc.
        
        request = {
            "action": mt5.TRADE_ACTION_DEAL,
            "symbol": symbol,
            "volume": lot,
            "type": order_type,
            "magic": 123456,
            "comment": comment,
            "type_time": mt5.ORDER_TIME_GTC,
            "type_filling": mt5.ORDER_FILLING_IOC, # Exness often uses IOC or FOK
        }
        
        if price:
            request["price"] = price
        if sl:
            request["sl"] = sl
        if tp:
            request["tp"] = tp

        # Handle Market Execution
        if order_type == mt5.ORDER_TYPE_BUY:
            request["price"] = mt5.symbol_info_tick(symbol).ask
        elif order_type == mt5.ORDER_TYPE_SELL:
            request["price"] = mt5.symbol_info_tick(symbol).bid

        result = mt5.order_send(request)
        if result.retcode != mt5.TRADE_RETCODE_DONE:
            logger.error(f"Order failed, retcode={result.retcode}")
            return None
        
        logger.info(f"Order placed successfully: {result}")
        return result
