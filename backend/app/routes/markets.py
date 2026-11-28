from fastapi import APIRouter, HTTPException
from app.models import Crop, CompareRequest
from app.services.market_service import get_market_data, MARKETS
from app.services.decision_engine import compare
router=APIRouter(prefix="/api",tags=["markets"])
@router.get("/markets")
def markets(crop: Crop="Tomato"):
    return {"locations":MARKETS,**get_market_data(crop)}
@router.post("/compare")
def compare_route(request: CompareRequest):
    try: return compare(request.context,get_market_data(request.context.crop))
    except ValueError as exc: raise HTTPException(422,str(exc)) from exc
