"""MCP capability endpoint tests."""

import pytest
from fastapi.testclient import TestClient


def test_mcp_capabilities_endpoint():
    """GET /mcp returns JSON capability listing."""
    from api.endpoints import app

    client = TestClient(app)
    response = client.get("/mcp")

    assert response.status_code == 200
    data = response.json()
    assert "name" in data
    assert "skills" in data
    assert len(data["skills"]) > 0
    assert data["skills"][0]["id"] == "mcp_skill_registry"
    # Verify second skill exists
    assert len(data["skills"]) > 1
    assert data["skills"][1]["id"] == "skill_catalog"


def test_root_endpoint():
    """GET / returns service info."""
    from api.endpoints import app

    client = TestClient(app)
    response = client.get("/")

    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "nexus-hub-146"
    assert data["status"] == "operational"
