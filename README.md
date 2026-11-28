# Kisan Awaaz
**Your harvest. Your voice. Your decision.**

A voice-first market decision assistant for small Indian farmers. Round 2, Scaler × Wispr Flow, Livelihoods and small business.

## Local preview (no deployment)
Docker: `docker compose up --build`, then open http://localhost:8000. No credentials are required.

For development, use two terminals:
1. `cd backend`, create/activate a Python 3.12 virtual environment, run `pip install -r requirements.txt`, then `uvicorn app.main:app --reload`.
2. `cd frontend`, run `npm install`, then `npm run dev`. Open http://localhost:5173. Vite proxies /api to the backend.

The earlier static prototype is retained in app/preview.html. Do not confuse it with the React frontend. No public deployment has been configured. The frontend entry point is nested in frontend/; no root index.html.

## Tests
From backend with dependencies installed: `python -m pytest -q`.
From frontend: `npm test` and `npm run build`.
The test files are included; execution and browser verification are pending.

## Features
- Browser microphone recognition and spoken responses in four selectable languages, subject to browser support.
- Rule-based crop, market, quantity and trader offer extraction with explicit session context.
- Transport-adjusted estimated selling proceeds and local trader comparisons.
- Synthetic no-key dataset; optional official AGMARKNET access and SQLite cache.
- Three.js stylized globe, market markers, original vector farmer and field scene, responsive React UI.

## Data
Sample prices are synthetic, not current rates. Optional DATA_GOV_IN_API_KEY is server-only. Official integration requires verification with valid credentials; only comparable date/grade/variety records are used. No live-price claim without a valid result. No guaranteed forecast or personal scheme status. No raw audio/transcript storage by this application.

## Documentation
See docs/ARCHITECTURE.md, API.md, DATA_SOURCES.md, DEMO_GUIDE.md, DEPLOYMENT.md and testing.md.
