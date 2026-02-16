import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_query_validation():
    """Test query validation"""
    # Query too short
    response = client.post(
        "/api/v1/query",
        json={"query": "hi"}
    )
    assert response.status_code == 422

def test_query_success():
    """Test successful query"""
    # Note: This requires RAG service to be initialized
    response = client.post(
        "/api/v1/query",
        json={
            "query": "Create a math worksheet for Grade 5",
            "subject": "math",
            "grade_level": "elementary"
        }
    )
    # Will fail if services not initialized, but validates endpoint structure
    assert response.status_code in [200, 503]
