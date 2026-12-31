# MarketFeed Alert and Broker Integration Experiments

This repository contains Python code and notebooks for reading MarketFeed-style alerts, testing trading logic and experimenting with broker/exchange integrations.

## Main components

- `src/email_monitor.py` — email-based alert monitoring.
- `src/execution_engine.py` — a CCXT-based exchange execution wrapper.
- `src/risk_manager.py` — position and loss-limit checks.
- `src/utils.py` — configuration, logging and indicator helpers.
- `digital_asset_handler.py` and `digital_asset_real_handler.py` — separate digital-asset order handlers. The second file explicitly uses live mode.
- `flattrade_handler.py` — an unfinished broker-handler example.
- `src/backtesting/` — notebooks for a simple backtest, strategy optimisation and risk analysis.
- `notebooks/live_execution_simulation.ipynb` — a simulation notebook.

## Setup

Use Python 3.8 or later. Create a virtual environment and install the packages in `requirements.txt`. Copy `.env.example` to `.env` and keep the example's testnet setting enabled while developing.

Do not commit `.env`, broker credentials, email passwords or API secrets. Use testnet or a paper account for initial checks.

## Important implementation notes

This repository is not a verified production trading service. The README previously listed several capabilities more broadly than the current code supports:

- The root-level `main.py` and `backtest.py` commands in the old instructions are not present; the main application code is under `src/`, and the backtesting material is notebook-based.
- `flattrade_handler.py` currently creates a session object but does not place an order. It returns a success-shaped response despite the order-placement section being a placeholder; do not treat that response as confirmation of a broker fill.
- `digital_asset_real_handler.py` creates a client with testnet disabled and can submit real orders when valid credentials are supplied. Do not run it with live keys unless the complete order path, limits and failure handling have been reviewed.
- The example environment file should be used for development only. A testnet flag does not by itself make every handler safe; check which handler is being called.

## Before any live use

Add tests for alert parsing, duplicate-signal handling, symbol and quantity validation, exchange precision, order-state reconciliation, partial fills, retries, position limits and daily-loss limits. Verify the actual broker response before reporting an order as successful.

This repository is for personal learning and experimentation. No profitability or production-readiness claim is made.
