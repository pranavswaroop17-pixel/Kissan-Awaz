"""Use official modal quotes only when comparable data exists for all three markets."""
import json, os, statistics
from datetime import datetime
from pathlib import Path
import httpx
from app import database

DATA = Path(__file__).resolve().parents[2] / "data"
MARKETS = json.loads((DATA/"markets.json").read_text(encoding="utf-8"))
SAMPLE = json.loads((DATA/"sample_prices.json").read_text(encoding="utf-8"))
SOURCE_URL = "https://data.gov.in/resource/current-daily-price-various-commodities-various-markets-mandi"
API_URL = "https://api.data.gov.in/resource/9ef84268-d588-465a-a308-a864a43d0070"

def sample(crop, reason="No official API key configured"):
    fixture = SAMPLE["crops"][crop]
    return {"mode":"sample","source":SAMPLE["source"],"as_of":None,"unit":"INR/kg","reason":reason,
        "prices":dict(zip([m["name"] for m in MARKETS],fixture["prices"])),
        "history":fixture["history"],"source_url":SOURCE_URL}

def record_date(raw):
    for fmt in ("%d/%m/%Y","%Y-%m-%d","%d-%m-%Y"):
        try: return datetime.strptime(raw,fmt).date().isoformat()
        except (ValueError,TypeError): pass
    return None

def comparable(crop, records):
    # Select a date/variety/grade shared by all target markets. Never mix sample and official rates.
    groups = {}
    for r in records:
        name = next((m["name"] for m in MARKETS if str(r.get("market","")).casefold() in {a.casefold() for a in m["aliases"]}),None)
        day=record_date(r.get("arrival_date"))
        variety=str(r.get("variety","")).strip().casefold()
        grade=str(r.get("grade","")).strip().casefold()
        try: price=float(r.get("modal_price"))/100
        except (TypeError,ValueError): continue
        if not name or not day or not variety or not grade or not 0 < price < 1000000 or str(r.get("commodity","")).casefold()!=crop.casefold(): continue
        groups.setdefault((day,variety,grade),{}).setdefault(name,[]).append(price)
    valid=[(key,values) for key,values in groups.items() if len(values)==len(MARKETS)]
    if not valid: return None
    (day,variety,grade),values=max(valid,key=lambda item:item[0])
    return {"mode":"official","source":"AGMARKNET via data.gov.in","source_url":SOURCE_URL,"as_of":day,
        "unit":"INR/kg","variety":variety,"grade":grade,"prices":{name:statistics.median(v) for name,v in values.items()},
        "history":[],"reason":"Reported modal prices; not guaranteed sale offers."}

def get_market_data(crop):
    key=os.getenv("DATA_GOV_IN_API_KEY")
    if not key: return sample(crop)
    try:
        cached=database.get(crop)
        if cached: return {**cached,"mode":"cached","reason":"Cached official snapshot; verify report date."}
    except (OSError, database.sqlite3.Error): pass
    try:
        with httpx.Client(timeout=6) as client:
            response=client.get(API_URL,params={"api-key":key,"format":"json","limit":1000,
                "filters[state]":"Karnataka","filters[commodity]":crop})
            response.raise_for_status()
            result=comparable(crop,response.json().get("records",[]))
        if result:
            try: database.put(crop,result)
            except (OSError,database.sqlite3.Error): pass
            return result
        return sample(crop,"No matching official date/variety/grade for all three markets")
    except (httpx.HTTPError,ValueError,TypeError):
        return sample(crop,"Official provider unavailable")
