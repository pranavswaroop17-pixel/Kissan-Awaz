from fastapi import APIRouter, HTTPException
from app.models import Query
from app.services.intent_engine import extract
from app.services.market_service import get_market_data
from app.services.decision_engine import compare
from app.services.language_service import answer
router=APIRouter(prefix="/api",tags=["assistant"])
@router.post("/assistant")
def ask(query: Query):
    try:
        intent,context=extract(query.text,query.context)
        result=compare(context,get_market_data(context.crop))
        return {"intent":intent,"answer":answer(intent,result,query.language),**result}
    except ValueError as exc: raise HTTPException(422,"Invalid quantity, offer or cost") from exc
