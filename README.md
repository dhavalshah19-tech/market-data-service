# Market Data Service

A FastAPI-based market data service with stock and crypto endpoints, plus a simple frontend dashboard.

## Project structure

- app.py contains the FastAPI application and routes
- config.py loads environment settings
- services/stocks.py provides Alpha Vantage-backed stock quote logic
- services/crypto.py provides crypto quote helpers
- index.html, styles.css, and app.js power the frontend dashboard

## 1. Create a virtual environment

```bash
cd market-data-service
python3 -m venv .venv
source .venv/bin/activate
```

## 2. Install dependencies

```bash
pip install -r requirements.txt
```

## 3. Set up the environment file

Copy the sample environment file and update it with your own values:

```bash
cp .env.example .env
```

Example contents:

```env
APP_NAME=Market Data Service
HOST=0.0.0.0
PORT=8000
ALPHA_VANTAGE_API_KEY=your_api_key_here
```

## 4. Run the FastAPI server

```bash
uvicorn app:app --reload
```

The API will be available at http://127.0.0.1:8000.

## 5. Run the frontend

Open index.html directly in a browser, or serve the project with a simple static server such as:

```bash
python3 -m http.server 5500
```

Then visit http://localhost:5500.

## API endpoints

- GET /health
- GET /stocks/{symbol}
- GET /crypto/{symbol}

## Git safety

The repository includes a .gitignore file to keep local-only files such as .env, virtual environments, and Python cache folders out of version control.
