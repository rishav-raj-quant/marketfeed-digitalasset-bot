# MarketFeed Webhook Bot — Current Audit Notes

This file records the current state of the repository after a documentation and safety review. It replaces older notes that referred to handler files and deployments that are not present in the current tree.

## Changes made

- Updated the Flask app to import the actual handler files: `digital_asset_handler.py` and `digital_asset_real_handler.py`.
- Added webhook-secret validation. Requests are rejected when the secret is missing or incorrect.
- Restricted the `/debug` endpoint to local debugging mode.
- Set the regular digital-asset handler to testnet by default.
- Added an explicit `LIVE_TRADING_ENABLED` check to production order handlers.
- Changed the Flattrade handler to return an error because order placement is not implemented.
- Rewrote setup guides that previously claimed a live deployment or successful order without current evidence.

## Current handler status

| Handler | Current behavior |
|---|---|
| Digital asset | Uses testnet by default; production mode requires explicit opt-in. |
| Digital asset live | Uses the production endpoint and requires `LIVE_TRADING_ENABLED=true`. |
| Flattrade | Not implemented; returns an error. |

## Not verified

- No live broker order has been placed as part of this repository review.
- No Railway deployment or public webhook URL has been verified.
- No end-to-end test has been run against an exchange account.
- The live handler still needs stronger exchange-filter validation, idempotency, position checks, partial-fill handling and order-status reconciliation.

## Safe development settings

```text
BINANCE_TESTNET=true
LIVE_TRADING_ENABLED=false
DEBUG=false
```

Keep credentials and the webhook secret in environment variables. Do not commit them.
