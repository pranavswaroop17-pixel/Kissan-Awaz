# Kisan Awaaz

**Your harvest. Your voice. Your decision.**

Voice-first market decision support for small Indian farmers. Scaler × Wispr Flow hackathon, Round 2 — Livelihoods and small business.

## Project status

Work-in-progress prototype for review. No deployment is configured by this commit. The current UI is a canvas/SVG interpretation of the cinematic India-focused design, not the final photorealistic mockup.

## Run locally — no API keys or build step

Requirements: Python 3 and a modern browser (Chrome recommended for the voice demonstration).

```sh
python -m http.server 8000 --bind 127.0.0.1 --directory app
```

Open **http://localhost:8000/preview.html**. On Windows, use `py` instead of `python` if needed.

Alternatively, using Docker:

```sh
docker build -t kisan-awaaz .
docker run --rm -p 127.0.0.1:8000:8000 kisan-awaaz
```

Then open the same local preview address. No secrets, environment variables or paid services are required to start.

## Source layout

- `app/preview.html` — semantic page and interactive assistant markup.
- `app/styles.css` — responsive dark glass UI and agricultural styling.
- `app/data.js` — explicitly synthetic market prices and price history.
- `app/assistant.js` — language-specific keyword parsing, session context, market comparison, input validation and browser speech APIs.
- `app/globe.js` — India-focused animated canvas globe.
- `Dockerfile` — optional local container preview.
- `docs/testing.md` — manual verification and demo scenarios.

## What the prototype does

Compare tomato, onion and potato scenarios in Kolar, Chikkaballapur and Bengaluru. Calculate estimated proceeds after transport, compare a local trader's offer, display sample price trends, and accept supported voice or text queries. The browser provides speech recognition and synthesis; English, Hindi, Kannada and Marathi are offered, but language availability varies. Text input is the fallback. The intent parser is rule-based, not a generative AI model.

## Data and limitations

All rates and trends are synthetic demonstration fixtures, not live mandi data. Future integration: [AGMARKNET open data](https://data.gov.in/resource/current-daily-price-various-commodities-various-markets-mandi). Estimates omit commissions, spoilage and quality adjustments. No guaranteed predictions or personal PM-Kisan status checks. Speech may be processed by the browser's speech service; this application does not store raw audio.

## Deployment

Not yet approved. Review the local UI and test the microphone before choosing Vercel or another host. No root index.html, GitHub Pages configuration, Vercel deployment or automated deployment workflow is included.

## Original repository description

# Kissan-Awaz
Kisan Awaaz is a multilingual, voice-first market intelligence assistant for Indian farmers that compares mandi prices, analyses market trends and calculates transport-adjusted selling returns to support informed selling decisions.
