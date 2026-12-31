# Webhook Connection Flow

This document describes the current intended flow. It does not claim that a public deployment is active.

## 1. Alert source

A chart alert sends a JSON POST request to the deployed Flask application's `/webhook` endpoint.

Example testnet payload:

```json
{
  "webhook_secret": "replace_with_your_webhook_secret",
  "broker": "DIGITAL_ASSET",
  "symbol": "BTCUSDT",
  "side": "buy",
  "quantity": 0.001,
  "type": "MARKET"
}
```

Do not put broker API keys in the alert body. The webhook secret is only for authenticating the alert request.

## 2. Flask receiver

The application is `src/main.py`. It:
1. Requires a configured `WEBHOOK_SECRET`.
2. Checks the header or JSON secret using a constant-time comparison.
3. Rejects unsupported broker names.
4. Routes the request to the selected handler.

The `/debug` route is disabled unless `DEBUG=true`.

## 3. Broker routing

- `DIGITAL_ASSET`: `digital_asset_handler.py`; testnet is the default.
- `BINANCE_REAL`: `digital_asset_real_handler.py`; requires `LIVE_TRADING_ENABLED=true`.
- `FLATTRADE`: returns an explicit not-implemented response. No order is placed.

## 4. Execution safeguards

Keep `BINANCE_TESTNET=true` and `LIVE_TRADING_ENABLED=false` while developing. The live handler can submit real futures orders if explicitly enabled, so it must not be treated as a paper-trading route.

Before live use, add and test exchange-specific quantity filters, idempotency, position limits, order-status polling, partial-fill handling, reduce-only exits and a recovery process. A successful HTTP response from the webhook is not proof that an order was filled.

## 5. Deployment

The repository includes a Procfile for Gunicorn. Deployment provider settings, environment variables, secrets and public URL must be configured by the repository owner. This file does not assert that the app is currently deployed or that any broker account is connected.
