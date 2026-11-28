# Deployment — not yet approved

Review the local Docker or Vite preview first. Do not enable GitHub Pages. For eventual Vercel deployment, configure frontend/ as the frontend project root and provide a reachable HTTPS backend with an /api reverse proxy or compatible serverless adapter. The local Vite proxy is not a production proxy. Configure backend secrets only on the server, never in VITE_* variables. Validate browser microphone permissions and CORS/same-origin setup before publishing. No public deployment or hosting account configuration is made by this repository update.
