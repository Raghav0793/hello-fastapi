from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello from my FDE setup"}


def test_item_id_must_be_a_number():
    response = client.get("/items/abc")
    assert response.status_code == 422