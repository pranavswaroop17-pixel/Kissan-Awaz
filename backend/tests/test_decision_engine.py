import pytest
from app.models import Context
from app.services.market_service import sample
from app.services.decision_engine import compare
def test_default():
    r=compare(Context(),sample("Tomato"))
    assert r["best"]["name"]=="Chikkaballapur"
    assert r["best"]["net"]==12600
    assert r["extra"]==1100
def test_trader():
    r=compare(Context(offer=30),sample("Tomato"))
    assert r["best"]["name"]=="Local trader" and r["best"]["net"]==15000
def test_bad_cost():
    with pytest.raises(ValueError):
        compare(Context(costs={"Kolar":-1}),sample("Tomato"))
