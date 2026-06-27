import json
import os
from typing import Any, Dict, Optional
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from config import settings


def get_stock_data(symbol: str) -> Optional[Dict[str, Any]]:
    if not symbol or not symbol.strip():
        raise ValueError("Symbol is required")

    api_key = (
        os.getenv("ALPHA_VANTAGE_API_KEY")
        or os.getenv("API_KEY")
        or settings.alpha_vantage_api_key
        or ""
    )
    if not api_key:
        raise ValueError("ALPHA_VANTAGE_API_KEY is not configured")

    normalized_symbol = symbol.strip().upper()
    params = urlencode(
        {
            "function": "GLOBAL_QUOTE",
            "symbol": normalized_symbol,
            "apikey": api_key,
        }
    )
    url = f"https://www.alphavantage.co/query?{params}"

    try:
        request = Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urlopen(request, timeout=10) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except (HTTPError, URLError, TimeoutError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"Unable to fetch stock data from Alpha Vantage: {exc}") from exc

    quote = payload.get("Global Quote", {})
    if not quote:
        raise RuntimeError("Alpha Vantage returned no global quote data")

    price = quote.get("05. price")
    latest_trading_day = quote.get("07. latest trading day")
    if not price or not latest_trading_day:
        raise RuntimeError("Alpha Vantage response is missing expected quote fields")

    return {
        "symbol": normalized_symbol,
        "price": float(price),
        "latest_trading_day": latest_trading_day,
        "source": "Alpha Vantage",
    }
