from backend.app.core.config import settings

def test_application_settings():
    assert settings.app_name == "Enterprise Financial Intelligence Platform"
    assert settings.app_version == "1.0.0"

def test_database_settings():
    assert settings.postgres_db
    assert settings.postgres_user
    assert settings.postgres_password
    assert settings.postgres_host
    assert settings.postgres_port>0