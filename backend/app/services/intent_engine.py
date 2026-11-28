"""Deterministic multilingual extraction, not a large language model."""
import json, re, unicodedata
from pathlib import Path
from app.models import Context

ALIASES=json.loads((Path(__file__).resolve().parents[2]/"data"/"aliases.json").read_text(encoding="utf-8"))
UNITS=r"(?:kg|kilograms?|kilos?|किलो|ಕೆಜಿ|ಕಿಲೋ|क्विंटल|quintals?|ಕ್ವಿಂಟಲ್|किलो그램)"
def normalize(text):
    return "".join(str(unicodedata.decimal(c)) if c.isdecimal() else c for c in text.casefold())
def extract(text, context: Context):
    s=normalize(text); update={}; recognized=False
    for field,group in [("crop","crops"),("market","markets")]:
        for value,aliases in ALIASES[group].items():
            if any(a.casefold() in s for a in aliases):
                update[field]=value; recognized=True; break
    # Trader offer and quantity have separate patterns; do not mistake ₹/kg for a quantity.
    offer=re.search(r"(?:₹\s*|(?:offer(?:s)?|भाव|ದರ|दर)\s*)(\d+(?:\.\d+)?)\s*(?:rupees?|रुपये|ರೂಪಾಯಿ|रुपये)?\s*(?:per\s*kg|/\s*kg|प्रति\s*किलो|ಕಿಲೋಗೆ)?",s)
    trader=any(x in s for x in ("trader","व्यापारी","व्यापारी","दलाल","ವ್ಯಾಪಾರಿ","offer"))
    if trader and not offer:
        offer=re.search(r"(\d+(?:\.\d+)?)\s*(?:rupees?|रुपये|ರೂಪಾಯಿ)\s*(?:per\s*kg|/kg|प्रति\s*किलो|ಕಿಲೋಗೆ)",s)
    if trader and offer: update["offer"]=float(offer.group(1)); recognized=True
    q=re.search(r"(\d+(?:\.\d+)?)\s*("+UNITS+r")",s)
    if q:
        value=float(q.group(1))
        if any(x in q.group(2) for x in ("quintal","क्विंटल","ಕ್ವಿಂಟಲ್")): value*=100
        update["quantity"]=value; recognized=True
    wait=any(x in s for x in ("tomorrow","wait","कल","रुक","ನಾಳೆ","ಕಾಯ","उद्या","थांब"))
    trend=any(x in s for x in ("trend","week","सप्ताह","हफ्ते","ವಾರ","आठवडा"))
    scheme=any(x in s for x in ("pm-kisan","pm kisan","पीएम किसान","ಪಿಎಂ ಕಿಸಾನ್","पीएम किसान"))
    compare=any(x in s for x in ("compare","sell","price","rate","बेच","भाव","रेट","ಬೆಲೆ","ಮಾರು","ದರ","विक","भाव"))
    intent="scheme" if scheme else "wait" if wait else "trend" if trend else "compare" if recognized or compare or trader else "unknown"
    return intent,Context.model_validate({**context.model_dump(),**update})
