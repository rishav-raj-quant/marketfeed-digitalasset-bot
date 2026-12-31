# Broker Handler Status

This note describes the broker handlers that are actually present in the repository.

## Digital asset testnet handler

- File: `digital_asset_handler.py`
- Uses the `BINANCE_TESTNET` environment variable.
- Defaults to testnet when the variable is not set.
- Production mode is blocked unless `LIVE_TRADING_ENABLED=true`.

## Digital asset live handler

- File: `digital_asset_real_handler.py`
- Uses the production API endpoint.
- Requires `LIVE_TRADING_ENABLED=true`.
- Do not enable it until webhook authentication, quantity/price validation, position limits, order-state reconciliation and recovery behavior have been reviewed.

## Flattrade handler

- File: `flattrade_handler.py`
- Order placement is not implemented.
- It returns an explicit error instead of a success-shaped response.

## Webhook routing

The Flask app is `src/main.py`. It routes:
- `broker: "DIGITAL_ASSET"` to the testnet-capable handler.
- `broker: "BINANCE_REAL"` to the live handler, only when live trading is explicitly enabled.
- `broker: "FLATTRADE"` to the not-implemented response.

Every webhook request must include the configured `WEBHOOK_SECRET` in the `X-Webhook-Secret` header or the `webhook_secret` JSON field.

## Firestore

`src/firestore_pnl.py` is present as a separate module. Do not assume order and trade records are written to Firestore by the current handlers; verify that integration before relying on it.

## Development rule

Keep `BINANCE_TESTNET=true` and `LIVE_TRADING_ENABLED=false` during development. Never commit API keys, webhook secrets or account credentials.
