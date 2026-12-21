from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app, headers={"x-api-key": "local-development-key"})


def test_health_endpoints() -> None:
    assert client.get("/health/live").json() == {"status": "alive"}
    assert client.get("/health/ready").status_code == 200


def test_protected_endpoint_requires_key() -> None:
    anonymous = TestClient(app)
    assert anonymous.post("/v1/transactions/score", json={}).status_code == 401


def test_high_risk_transaction_is_declined() -> None:
    response = client.post(
        "/v1/transactions/score",
        json={
            "transaction_id": "tx1",
            "account_id": "a1",
            "amount": 5000,
            "country": "ZZ",
            "device_age_days": 0,
            "velocity_1h": 10,
        },
    )
    assert response.status_code == 200
    body = response.json()
    assert body["decision"] == "decline"
    assert body["risk_score"] >= 0.8
    assert "high_velocity" in body["reasons"]


def test_normal_transaction_is_approved() -> None:
    body = client.post(
        "/v1/transactions/score",
        json={
            "transaction_id": "tx2",
            "account_id": "a1",
            "amount": 20,
            "country": "US",
            "device_age_days": 100,
            "velocity_1h": 1,
        },
    ).json()
    assert body["decision"] == "approve"
