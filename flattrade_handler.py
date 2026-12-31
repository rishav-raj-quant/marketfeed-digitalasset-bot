def handle_flattrade_order(data):
    """Return a clear not-implemented response; this file does not place broker orders."""
    return {
        "status": "error",
        "broker": "flattrade",
        "message": "Flattrade order placement is not implemented in this repository."
    }
