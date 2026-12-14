import pytest
from data.fetch_weather import fetch_weather
from backend.main import RiskRequest
from pydantic import ValidationError


def test_invalid_latitude():
    with pytest.raises(ValueError):
        fetch_weather(100, 80, "2024-01-01", "2024-01-02")


def test_invalid_longitude():
    with pytest.raises(ValueError):
        fetch_weather(16, 200, "2024-01-01", "2024-01-02")


def test_invalid_date_range():
    with pytest.raises(ValueError):
        fetch_weather(16, 80, "2024-02-01", "2024-01-01")


def test_invalid_humidity():
    with pytest.raises(ValidationError):
        RiskRequest(
            crop="Rice",
            region="Guntur",
            temp_mean_c=30,
            humidity_pct=120,
            rain_mm=10,
        )


def test_valid_risk_request():
    request = RiskRequest(
        crop="Rice",
        region="Guntur",
        temp_mean_c=30,
        humidity_pct=75,
        rain_mm=10,
    )
    assert request.soil_ph == 7.0
