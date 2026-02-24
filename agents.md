# Trading Bot Agent Reference (agents.md)

## Project Overview
This is a MetaTrader 5 trading bot for XAUUSD (Gold) built with Python. It supports modular strategies (DCA and Grid) and a dry-run mode for simulation.

## Core Principles
1. **Safety First**: Always check `DRY_RUN` flag. If `True`, do not place real trades (or use a demo account).
2. **Modularity**: DCA and Grid strategies must remain decoupled. Users can run either or both.
3. **Robust Connection**: Ensure MT5 is initialized and logged in before any operation.

## Strategy Logic

### 1. DCA (Dollar Cost Averaging)
- **Goal**: Lower the average price of a position by buying more as price moves against the initial entry.
- **Trigger**: New entries are made at set percentage or pip intervals.
- **Exit**: Take profit based on the average price of the entire basket.

### 2. Grid Trading
- **Goal**: Profit from market volatility by placing buy and sell orders at regular intervals.
- **Structure**: A "grid" of orders above and below the current price.
- **Execution**: When a buy order is hit, a sell order is placed above it; when a sell order is hit, a buy order is placed below it.

## File Structure
- `main.py`: Runner for strategies.
- `config.py`: Configuration loader.
- `src/mt5_connector.py`: MT5 interface.
- `src/strategies/`: Directory for strategy implementation.
  - `base.py`: Base strategy class.
  - `dca.py`: DCA implementation.
  - `grid.py`: Grid implementation.

## Naming Conventions
- Variables: `snake_case`
- Classes: `PascalCase`
- Constants: `SCREAMING_SNAKE_CASE`

## Vibe Coding Instructions
When helping with code:
- Maintain the modularity between Grid and DCA.
- Ensure all trade operations are logged clearly.
- Respect the `DRY_RUN` configuration.
