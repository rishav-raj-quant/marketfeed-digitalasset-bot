# Execution Setup Checklist

This file replaces earlier instructions that assumed a live deployment and working broker handlers. Those assumptions are not verified.

## Current status

- The Flask app is in `src/main.py`.
- The webhook endpoint requires `WEBHOOK_SECRET`.
- The regular digital-asset handler defaults to testnet.
- Live order handlers require `LIVE_TRADING_ENABLED=true`.
- The Flattrade handler is not implemented and returns an error.
- No active Railway deployment or successful broker order is claimed by this repository.

## Local setup

1. Create a Python virtual environment.
2. Install `requirements.txt`.
3. Copy `.env.example` to `.env`.
4. Set a long random `WEBHOOK_SECRET`.
5. Add testnet API credentials only.
6. Keep `BINANCE_TESTNET=true`.
7. Keep `LIVE_TRADING_ENABLED=false`.

Run the app from the repository root:

```bash
python -m src.main
```

## Test payload

Send a POST request to the local `/webhook` endpoint with the secret in the JSON body:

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

Use a testnet account and verify the response and exchange order history separately. The webhook's HTTP response alone is not proof of a filled order.

## Live execution

Do not follow the old steps that changed `BINANCE_TESTNET=false` as the only requirement for live trading. Live execution also requires the explicit live-trading flag, a valid secret, broker credentials, correct exchange filters and tested order-state handling. The live route can place real futures orders and should only be enabled after an independent code review and test plan.
