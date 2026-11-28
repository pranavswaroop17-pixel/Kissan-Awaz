from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import markets, assistant
app=FastAPI(title="Kisan Awaaz API",version="0.2.0",description="Voice-first market decision support. Sample mode requires no credentials.")
app.add_middleware(CORSMiddleware,allow_origins=["http://localhost:5173","http://127.0.0.1:5173"],allow_methods=["GET","POST"],allow_headers=["Content-Type"])
app.include_router(markets.router)
app.include_router(assistant.router)
@app.get("/api/health")
def health(): return {"status":"ok"}
