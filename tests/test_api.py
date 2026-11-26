"""API testing with Playwright's request context (Postman-style checks).

These demonstrate the "test APIs and check data between front end and back end"
skill using a public REST test API.
"""

from playwright.sync_api import sync_playwright


def test_get_single_user_returns_expected_shape():
    with sync_playwright() as p:
        request = p.request.new_context(base_url="https://reqres.in")
        response = request.get("/api/users/2")

        assert response.status == 200
        data = response.json()
        assert data["data"]["id"] == 2
        assert data["data"]["email"].endswith("@reqres.in")
        assert "first_name" in data["data"]
        assert "last_name" in data["data"]


def test_get_missing_user_returns_404():
    with sync_playwright() as p:
        request = p.request.new_context(base_url="https://reqres.in")
        response = request.get("/api/users/9999")

        assert response.status == 404


def test_create_user_returns_201_and_echoes_payload():
    with sync_playwright() as p:
        request = p.request.new_context(base_url="https://reqres.in")
        response = request.post(
            "/api/users",
            data={"name": "Dipesh", "job": "QA Engineer"},
        )

        assert response.status == 201
        data = response.json()
        assert data["name"] == "Dipesh"
        assert data["job"] == "QA Engineer"
