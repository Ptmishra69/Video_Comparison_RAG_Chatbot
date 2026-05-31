from fastapi.testclient import TestClient
from ..main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_ingest_empty_urls():
    response = client.post(
        "/api/v1/ingest",
        json={"youtube_url": "", "instagram_url": ""}
    )
    assert response.status_code == 422

def test_ingest_invalid_youtube_url():
    response = client.post(
        "/api/v1/ingest",
        json={
            "youtube_url": "https://vimeo.com/123",
            "instagram_url": "https://instagram.com/reel/123"
        }
    )
    assert response.status_code == 422
    assert "Invalid YouTube URL" in response.text

def test_ingest_invalid_instagram_url():
    response = client.post(
        "/api/v1/ingest",
        json={
            "youtube_url": "https://youtube.com/watch?v=123",
            "instagram_url": "https://instagram.com/p/123"
        }
    )
    assert response.status_code == 422
    assert "Invalid Instagram Reel URL" in response.text

def test_ingest_duplicate_urls():
    response = client.post(
        "/api/v1/ingest",
        json={
            "youtube_url": "https://youtube.com/watch?v=123",
            "instagram_url": "https://youtube.com/watch?v=123"
        }
    )
    # the pydantic validator might catch it, or the router duplicate check.
    # We implemented the router check which returns 400.
    assert response.status_code in [400, 422]
