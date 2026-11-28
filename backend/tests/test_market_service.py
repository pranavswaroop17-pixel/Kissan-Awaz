from app.services.market_service import comparable
def test_comparable():
    rows=[{"market":m,"commodity":"Tomato","variety":"Other","grade":"FAQ","arrival_date":"27/11/2026","modal_price":p}
          for m,p in [("Kolar",2400),("Chikkaballapur",2700),("Bangalore",2600)]]
    data=comparable("Tomato",rows)
    assert data["prices"]["Kolar"]==24 and data["as_of"]=="2026-11-27"
    assert comparable("Tomato",rows[:2]) is None
