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

Use Python 3.8 or later. Create a virtual environment and install the packages in `requirements.txt`. Copy `.env.example` to `.env`, set a long random `WEBHOOK_SECRET`, keep `BINANCE_TESTNET=true`, and leave `LIVE_TRADING_ENABLED=false` while developing.

Do not commit `.env`, broker credentials, email passwords or API secrets. Use testnet or a paper account for initial checks.

## Important implementation notes

This repository is not a verified production trading service. The README previously listed several capabilities more broadly than the current code supports:

- The Flask webhook application is `src/main.py`; start it with `python -m src.main`. The backtesting material is notebook-based.
- `flattrade_handler.py` does not place orders and now returns an explicit not-implemented error.
- `digital_asset_real_handler.py` uses live mode and now requires `LIVE_TRADING_ENABLED=true` as an explicit opt-in. Keep this false during development. The ordinary digital-asset handler defaults to testnet and also blocks production mode unless the same flag is enabled.
- The `/webhook` endpoint now requires the configured secret in the `X-Webhook-Secret` header or a `webhook_secret` JSON field. The public debug endpoint is disabled unless `DEBUG=true`. The testnet flag does not make every handler safe; check which handler is being called.

## Before any live use

Add tests for alert parsing, duplicate-signal handling, symbol and quantity validation, exchange precision, order-state reconciliation, partial fills, retries, position limits and daily-loss limits. Verify the actual broker response before reporting an order as successful.

This repository is for personal learning and experimentation. No profitability or production-readiness claim is made.
