# Architecture

React + TypeScript + Vite frontend → same-origin /api → FastAPI routes → intent, market, decision and language services. SQLite stores only official market snapshots. Context travels in the request and response; no account or transcript persistence. Speech recognition and synthesis are browser services. Three.js rendering is independent of the API. Docker builds the frontend and serves its bundle from FastAPI.
