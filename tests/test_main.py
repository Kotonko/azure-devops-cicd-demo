from app.main import get_app_status


def test_app_status_healthy():
    result = get_app_status()
    assert result["service"] == "azure-devops-cicd-demo"
    assert result["status"] == "healthy"
    assert result["version"] == "1.0.0"
