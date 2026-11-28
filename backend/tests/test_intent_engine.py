from app.models import Context
from app.services.intent_engine import extract
def test_hindi_quantity():
    i,c=extract("५०० किलो टमाटर कोलार",Context())
    assert (i,c.crop,c.quantity,c.market)==("compare","Tomato",500,"Kolar")
def test_quintal():
    i,c=extract("2 quintals onion",Context())
    assert c.quantity==200 and c.crop=="Onion"
def test_follow_up():
    i,c=extract("Should I wait until tomorrow?",Context(crop="Potato",quantity=300))
    assert i=="wait" and c.crop=="Potato" and c.quantity==300
def test_offer():
    i,c=extract("Trader offers 20 rupees per kg",Context())
    assert c.offer==20 and c.quantity==500
