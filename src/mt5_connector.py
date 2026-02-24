try:
    from mt5linux import MetaTrader5
    MT5_LINUX_AVAILABLE = True
except ImportError:
    MT5_LINUX_AVAILABLE = False

try:
    import MetaTrader5 as native_mt5
    MT5_NATIVE_AVAILABLE = True
except ImportError:
    native_mt5 = None
    MT5_NATIVE_AVAILABLE = False

import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Global mt5 variable that will be populated after connection
mt5 = None

class MT5Connector:
    def __init__(self, login, password, server):
        self.login = login
        self.password = password
        self.server = server
        self.mt5 = None

    def connect(self):
        global mt5
        
        # Try mt5linux first (for Linux)
        if MT5_LINUX_AVAILABLE:
            try:
                logger.info("Connecting via mt5linux...")
                self.mt5 = MetaTrader5()
                mt5 = self.mt5 # Update global reference for strategies
                if not self.mt5.initialize():
                    logger.error(f"mt5linux initialize() failed.")
                    return False
            except Exception as e:
                logger.error(f"Could not connect to mt5linux bridge: {e}")
                logger.info("Make sure the MT5 bridge server is running in Wine.")
                return False
        
        # Fallback to native MetaTrader5 (for Windows)
        elif MT5_NATIVE_AVAILABLE:
            logger.info("Connecting via native MetaTrader5...")
            self.mt5 = native_mt5
            mt5 = self.mt5
            if not self.mt5.initialize():
                logger.error(f"native initialize() failed, error code = {self.mt5.last_error()}")
                return False
        
        else:
            logger.error("No MetaTrader5 library available.")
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
        if mt5:
            mt5.shutdown()
        logger.info("MT5 connection closed.")

    def get_symbol_info(self, symbol):
        if not mt5:
            return None
        info = mt5.symbol_info(symbol)
        if info is None:
            logger.error(f"Symbol {symbol} not found.")
        return info

    def get_tick(self, symbol):
        if not mt5:
            return None
        tick = mt5.symbol_info_tick(symbol)
        if tick is None:
            logger.error(f"Failed to get tick for {symbol}")
        return tick

    def place_order(self, symbol, order_type, lot, price=None, sl=None, tp=None, comment=""):
        if not mt5:
            logger.error("Cannot place order: MT5 not connected.")
            return None

        request = {
            "action": mt5.TRADE_ACTION_DEAL,
            "symbol": symbol,
            "volume": lot,
            "type": order_type,
            "magic": 123456,
            "comment": comment,
            "type_time": mt5.ORDER_TIME_GTC,
            "type_filling": mt5.ORDER_FILLING_IOC,
        }
        
        if price:
            request["price"] = price
        if sl:
            request["sl"] = sl
        if tp:
            request["tp"] = tp

        # Handle Market Execution
        tick = mt5.symbol_info_tick(symbol)
        if not tick:
            logger.error(f"Could not get tick for {symbol} to place order.")
            return None

        if order_type == mt5.ORDER_TYPE_BUY:
            request["price"] = tick.ask
        elif order_type == mt5.ORDER_TYPE_SELL:
            request["price"] = tick.bid

        result = mt5.order_send(request)
        if not result or result.retcode != mt5.TRADE_RETCODE_DONE:
            logger.error(f"Order failed, result={result}")
            return None
        
        logger.info(f"Order placed successfully: {result}")
        return result
