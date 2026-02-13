import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

LATITUDE = 40.7128
LONGITUDE = -74.0060

def test_current_weather():
    response = client.get(f"/current-weather?latitude={LATITUDE}&longitude={LONGITUDE}")
    assert response.status_code == 200
    assert "temperature" in response.json() or response.json() == {}

def test_forecast():
    response = client.get(f"/forecast?latitude={LATITUDE}&longitude={LONGITUDE}")
    assert response.status_code == 200
    assert "temperature_2m" in response.json() or response.json() == {}
