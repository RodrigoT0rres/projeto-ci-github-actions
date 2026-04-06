from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_somar():
    response = client.get("/somar/10/20")
    assert response.status_code == 200
    assert response.json() == {"resultado": 30}


def test_somar_negativos():
    response = client.get("/somar/-5/3")
    assert response.status_code == 200
    assert response.json() == {"resultado": -2}


def test_multiplicar():
    response = client.get("/multiplicar/2/2")
    assert response.status_code == 200
    assert response.json() == {"resultado": 4}


def test_multiplicar_por_zero():
    response = client.get("/multiplicar/7/0")
    assert response.status_code == 200
    assert response.json() == {"resultado": 0}
