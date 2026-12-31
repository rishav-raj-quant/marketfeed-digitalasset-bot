# Quick Start — Local Testnet

Use this guide for local development only. It does not assume that a Railway service or broker account is already connected.

## 1. Install

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

## 2. Configure

Copy `.env.example` to `.env` and set:

- `WEBHOOK_SECRET` to a long random value.
- `BINANCE_API_KEY` and `BINANCE_API_SECRET` to testnet credentials.
- `BINANCE_TESTNET=true`.
- `LIVE_TRADING_ENABLED=false`.

Do not commit `.env`.

## 3. Start the Flask app

From the repository root:

```bash
python -m src.main
```

## 4. Send a test alert

POST this JSON to `http://127.0.0.1:8080/webhook`:

```json
{
  "webhook_secret": "your_local_webhook_secret",
  "broker": "DIGITAL_ASSET",
  "symbol": "BTCUSDT",
  "side": "buy",
  "quantity": 0.001,
  "type": "MARKET"
}
```

Check the server log and the testnet account separately. A successful HTTP response does not necessarily mean the exchange filled the order.

## 5. Current limitations

The Flattrade handler is not implemented. The live digital-asset route requires an explicit opt-in and has not been independently validated for partial fills, duplicate signals or order-state reconciliation. Keep live trading disabled.
