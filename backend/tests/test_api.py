from fastapi.testclient import TestClient
from app.main import app
client=TestClient(app)
def test_health(): assert client.get("/api/health").json()=={"status":"ok"}
def test_no_key(monkeypatch):
    monkeypatch.delenv("DATA_GOV_IN_API_KEY",raising=False)
    r=client.post("/api/assistant",json={"text":"500 kg tomatoes in Kolar"})
    assert r.status_code==200
    assert r.json()["data"]["mode"]=="sample"
    assert r.json()["best"]["net"]==12600
def test_invalid():
    assert client.post("/api/compare",json={"context":{"quantity":0}}).status_code==422
