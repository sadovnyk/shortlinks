URL = "https://example.com/some/long/path"


def test_health_reports_database_and_version(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert "version" in response.json()


def test_create_and_read_link(client):
    created = client.post("/links", json={"url": URL})
    assert created.status_code == 201
    code = created.json()["code"]

    found = client.get(f"/links/{code}")
    assert found.status_code == 200
    assert found.json()["url"] == URL
    assert found.json()["clicks"] == 0


def test_redirect_counts_clicks(client):
    code = client.post("/links", json={"url": URL}).json()["code"]

    response = client.get(f"/{code}")
    assert response.status_code == 307
    assert response.headers["location"] == URL
    client.get(f"/{code}")

    assert client.get(f"/links/{code}").json()["clicks"] == 2


def test_unknown_code_returns_404(client):
    assert client.get("/nope99").status_code == 404
    assert client.get("/links/nope99").status_code == 404


def test_invalid_url_is_rejected(client):
    assert client.post("/links", json={"url": "not-a-url"}).status_code == 422


def test_link_with_author(client):
    created = client.post("/links", json={"url": URL, "author": "Taras"})
    assert created.status_code == 201
    assert created.json()["author"] == "Taras"


def test_link_without_author(client):
    created = client.post("/links", json={"url": URL})
    assert created.status_code == 201
    assert created.json()["author"] is None
