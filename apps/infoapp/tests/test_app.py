import app as infoapp_module


def test_home_returns_200():
    client = infoapp_module.app.test_client()

    response = client.get("/app1/")

    assert response.status_code == 200


def test_home_contains_application_name():
    client = infoapp_module.app.test_client()

    response = client.get("/app1/")

    assert b"WrongName" in response.data


def test_home_displays_version(monkeypatch):
    monkeypatch.setattr(infoapp_module, "VERSION", "3.0.0")

    client = infoapp_module.app.test_client()

    response = client.get("/app1/")

    assert b"Version: 3.0.0" in response.data


def test_health_returns_200():
    client = infoapp_module.app.test_client()

    response = client.get("/app1/health")

    assert response.status_code == 200


def test_health_returns_correct_json():
    client = infoapp_module.app.test_client()

    response = client.get("/app1/health")

    data = response.get_json()

    assert data["status"] == "healthy"
    assert data["application"] == "InfoApp"