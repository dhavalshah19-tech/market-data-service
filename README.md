# Market Data Service

A starter FastAPI project for serving market data endpoints for stocks and cryptocurrencies.

## Structure

- `app.py` contains the FastAPI application and routes
- `config.py` loads environment settings
- `services/stocks.py` provides stock data helpers
- `services/crypto.py` provides crypto data helpers

## Run locally

```bash
cd market-data-service
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app:app --reload
```

## Endpoints

- `GET /health`
- `GET /stocks/{symbol}`
- `GET /crypto/{symbol}`
