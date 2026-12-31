# Digital Asset Testnet Connection

This guide covers the testnet handler in the current repository. It does not claim that live execution has been tested.

## 1. Create testnet credentials

Create API credentials in the exchange's official test environment. Use testnet credentials only. Do not paste keys into source files or commit them to Git.

## 2. Configure environment variables

Copy `.env.example` to `.env` and set:

```text
WEBHOOK_SECRET=your_long_random_webhook_secret
BINANCE_API_KEY=your_testnet_api_key
BINANCE_API_SECRET=your_testnet_api_secret
BINANCE_TESTNET=true
LIVE_TRADING_ENABLED=false
```

The regular handler defaults to testnet. If `BINANCE_TESTNET=false`, it also requires `LIVE_TRADING_ENABLED=true`.

## 3. Start the application

From the repository root:

```bash
python -m src.main
```

The app listens on the port specified by `PORT`, defaulting to 8080.

## 4. Test the webhook

Send a POST request to `/webhook` with a valid JSON body and the webhook secret. Example:

```json
{
  "webhook_secret": "your_long_random_webhook_secret",
  "broker": "DIGITAL_ASSET",
  "symbol": "BTCUSDT",
  "side": "buy",
  "quantity": 0.001,
  "type": "MARKET"
}
```

Verify the order in the testnet account. Do not infer a fill from the Flask response alone.

## 5. Before enabling live trading

The live handler can submit real futures orders. Review exchange filters, quantity precision, margin mode, leverage, order idempotency, partial fills, order-status reconciliation and emergency-stop behavior. The current repository has not completed that review, so leave `LIVE_TRADING_ENABLED=false`.
