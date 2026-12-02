from app import app

def test_home():
    response = client.get("/")
    data = response.get_json()

    assert response.status_code == 200
    assert data["status"] == "ok"
    assert data["message"] == "CI/CD pipeline worked automatically!"
    assert data["version"] == "2.0"
    
def test_home_route():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "ok"


def test_health_route():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "healthy"

