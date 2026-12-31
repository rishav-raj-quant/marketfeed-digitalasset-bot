from flask import Flask, request, jsonify
import hmac
import logging
import os
import traceback

app = Flask(__name__)
logger = logging.getLogger(__name__)

STARTUP_ERRORS = []

try:
    from digital_asset_real_handler import handle_real_binance_order
except Exception as exc:
    STARTUP_ERRORS.append(f"DigitalAsset live handler import failed: {exc}")
    def handle_real_binance_order(data):
        return {"status": "error", "message": "Live digital-asset handler is unavailable."}

try:
    from digital_asset_handler import handle_binance_order
except Exception as exc:
    STARTUP_ERRORS.append(f"DigitalAsset handler import failed: {exc}")
    def handle_binance_order(data):
        return {"status": "error", "message": "Digital-asset handler is unavailable."}

try:
    from flattrade_handler import handle_flattrade_order
except Exception as exc:
    STARTUP_ERRORS.append(f"Flattrade handler import failed: {exc}")
    def handle_flattrade_order(data):
        return {"status": "error", "message": "Flattrade handler is unavailable."}


@app.route("/")
def home():
    status = "Healthy" if not STARTUP_ERRORS else "Degraded"
    return jsonify({
        "status": status,
        "message": "MarketFeed webhook service",
        "webhook_auth_required": True,
        "live_trading_opt_in_enabled": os.getenv("LIVE_TRADING_ENABLED", "false").lower() == "true",
    }), 200


@app.route("/debug")
def debug_logs():
    """Expose startup diagnostics only when local debugging is explicitly enabled."""
    if os.getenv("DEBUG", "false").lower() != "true":
        return jsonify({"status": "not_found"}), 404
    return "<pre>" + "\n\n".join(STARTUP_ERRORS) + "</pre>" if STARTUP_ERRORS else "No startup errors."


@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"status": "error", "message": "A JSON object is required."}), 400

    expected_secret = os.getenv("WEBHOOK_SECRET")
    if not expected_secret:
        logger.error("WEBHOOK_SECRET is not configured; refusing webhook requests.")
        return jsonify({"status": "error", "message": "Webhook authentication is not configured."}), 503

    supplied_secret = request.headers.get("X-Webhook-Secret") or data.get("webhook_secret", "")
    if not isinstance(supplied_secret, str) or not hmac.compare_digest(supplied_secret, expected_secret):
        return jsonify({"status": "error", "message": "Unauthorized webhook request."}), 401

    data.pop("webhook_secret", None)
    broker = str(data.get("broker", "DIGITAL_ASSET")).upper()

    try:
        if broker == "FLATTRADE":
            return jsonify(handle_flattrade_order(data)), 501

        if broker == "BINANCE_REAL":
            live_enabled = os.getenv("LIVE_TRADING_ENABLED", "false").lower() == "true"
            if not live_enabled:
                return jsonify({
                    "status": "error",
                    "message": "Live trading is disabled. Set LIVE_TRADING_ENABLED only after reviewing the live order path."
                }), 403
            return jsonify(handle_real_binance_order(data))

        if broker == "DIGITAL_ASSET":
            return jsonify(handle_binance_order(data))

        return jsonify({"status": "error", "message": f"Unsupported broker: {broker}"}), 400

    except Exception:
        logger.exception("Webhook processing failed.")
        return jsonify({"status": "error", "message": "Webhook processing failed. Check server logs."}), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
