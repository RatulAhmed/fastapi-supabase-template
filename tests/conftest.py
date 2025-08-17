import pytest
from fastapi.testclient import TestClient
from app.main import app

@pytest.fixture
def client():
    """Test client fixture."""
    return TestClient(app)


@pytest.fixture
def sample_game_data():
    """Sample game data for testing."""
    return {
        "id": "test_game_1",
        "home_team": "Lakers",
        "away_team": "Warriors",
        "spread": -3.5,
        "home_odds": -110,
        "away_odds": 110,
        "game_date": "2024-01-15T20:00:00",
        "sport": "Basketball",
        "league": "NBA"
    }
