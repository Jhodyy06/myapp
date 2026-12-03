from app import app

def test_health():
    client = app.test_client()
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json()["status"] == "ok"

def test_version():
    from app import app as flask_app
    client = flask_app.test_client()
    res = client.get("/version")
    assert res.status_code == 200
    assert res.get_json() == {"version": "9.9.9"}
