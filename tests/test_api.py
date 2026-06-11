from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "app" in response.json()


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_and_get_item():
    response = client.post("/items", json={"name": "Widget", "description": "A test widget"})
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Widget"
    item_id = data["id"]

    response = client.get(f"/items/{item_id}")
    assert response.status_code == 200
    assert response.json()["name"] == "Widget"


def test_update_item():
    response = client.post("/items", json={"name": "OldName"})
    item_id = response.json()["id"]

    response = client.put(f"/items/{item_id}", json={"name": "NewName"})
    assert response.status_code == 200
    assert response.json()["name"] == "NewName"


def test_delete_item():
    response = client.post("/items", json={"name": "ToDelete"})
    item_id = response.json()["id"]

    response = client.delete(f"/items/{item_id}")
    assert response.status_code == 204

    response = client.get(f"/items/{item_id}")
    assert response.status_code == 404


def test_get_nonexistent_item():
    response = client.get("/items/99999")
    assert response.status_code == 404
