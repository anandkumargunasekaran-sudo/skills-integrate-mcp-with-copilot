import sys
from pathlib import Path

from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.app import app


def test_github_skills_activity_is_available():
    client = TestClient(app)
    response = client.get("/activities")

    assert response.status_code == 200
    data = response.json()
    assert "GitHub Skills" in data
    assert data["GitHub Skills"]["description"] == "Learn practical coding and collaboration skills through the GitHub Skills program"
    assert data["GitHub Skills"]["schedule"] == "Wednesdays, 3:30 PM - 4:30 PM"
    assert data["GitHub Skills"]["max_participants"] == 15
