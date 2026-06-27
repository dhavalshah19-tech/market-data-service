from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from config import settings
from services.stocks import get_stock_data
from services.crypto import get_crypto_data

app = FastAPI(title=settings.app_name, version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5500"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health_check() -> dict:
    return {"status": "ok", "service": settings.app_name}


@app.get("/stocks/{symbol}")
async def stock_quote(symbol: str) -> dict:
    try:
        return get_stock_data(symbol)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc


@app.get("/crypto/{symbol}")
async def crypto_quote(symbol: str) -> dict:
    data = get_crypto_data(symbol)
    if not data:
        return JSONResponse(status_code=404, content={"detail": "Crypto not found"})
    return data


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app:app", host=settings.host, port=settings.port, reload=True)
