import app as statusapp_module


def test_home_returns_200():
    client = statusapp_module.app.test_client()

    response = client.get("/app2/")

    assert response.status_code == 200


def test_home_contains_application_name():
    client = statusapp_module.app.test_client()

    response = client.get("/app2/")

    assert b"StatusApp" in response.data


def test_home_contains_service_status():
    client = statusapp_module.app.test_client()

    response = client.get("/app2/")

    assert b"Service is running" in response.data


def test_health_returns_200():
    client = statusapp_module.app.test_client()

    response = client.get("/app2/health")

    assert response.status_code == 200


def test_health_returns_correct_json():
    client = statusapp_module.app.test_client()

    response = client.get("/app2/health")

    data = response.get_json()

    assert data["status"] == "healthy"
    assert data["application"] == "StatusApp"