from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_ingest():
    response = client.post(
        "/v1/ingest",
        json={
            "batch_id": "batch_1",
            "readings": [
                {"sensor_id": "sensor_000001", "value": 10},
                {"sensor_id": "sensor_000002", "value": 20},
            ],
        },
    )

    assert response.status_code == 200
    assert response.json()["batch_id"] == "batch_1"
    assert response.json()["summary"] == {
        "processed_count": 2,
        "average_value": 15.0,
        "sample_zone": "zone_alpha_sector_1",
    }
