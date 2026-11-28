# API

- GET /api/health — readiness.
- GET /api/markets?crop=Tomato — data provenance, location records and prices.
- POST /api/compare — JSON {"context":{"crop":"Tomato","quantity":500,"market":"Kolar"}} (default costs supplied by model).
- POST /api/assistant — JSON {"text":"500 kg tomatoes in Kolar","language":"en-IN"}. Optional context preserves prior crop, quantity, market, costs and trader offer.
- OpenAPI at /docs. Invalid values return HTTP 422. The response includes rows, best, baseline, extra, data, context and disclaimer. Assistant adds intent and answer.
