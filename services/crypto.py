from typing import Any, Dict, Optional


def get_crypto_data(symbol: str) -> Optional[Dict[str, Any]]:
    if not symbol:
        return None

    return {
        "symbol": symbol.upper(),
        "price": 4567.89,
        "currency": "USD",
        "source": "demo",
    }
