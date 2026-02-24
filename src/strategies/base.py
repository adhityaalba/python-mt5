from abc import ABC, abstractmethod
import logging

class BaseStrategy(ABC):
    def __init__(self, connector, config, name):
        self.connector = connector
        self.config = config
        self.name = name
        self.logger = logging.getLogger(name)

    @abstractmethod
    def run(self):
        """Execute the strategy logic."""
        pass

    def log(self, message, level=logging.INFO):
        self.logger.log(level, f"[{self.name}] {message}")
