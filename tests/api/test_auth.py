import pytest
from src.backend.app import create_app
from src.backend.config import TestConfig
from src.backend.extensions import db
from src.backend.models.user import User


@pytest.fixture
def app():
    app = create_app(TestConfig)
    with app.app_context():
        db.create_all()
        yield app
        db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


def test_health(client):
    res = client.get("/api/health")
    assert res.status_code == 200


def test_register_user(client):
    res = client.post("/api/auth/register", json={
        "cedula": "12345678",
        "nombre": "Test User",
        "rol": "Administrador",
        "password": "secure123",
    })
    assert res.status_code == 201
    data = res.get_json()
    assert data["user"]["cedula"] == "12345678"
    assert data["user"]["rol"] == "Administrador"


def test_register_duplicate_cedula(client):
    client.post("/api/auth/register", json={
        "cedula": "12345678",
        "nombre": "User One",
        "rol": "Administrador",
        "password": "secure123",
    })
    res = client.post("/api/auth/register", json={
        "cedula": "12345678",
        "nombre": "User Two",
        "rol": "Diseno",
        "password": "other456",
    })
    assert res.status_code == 409


def test_register_invalid_role(client):
    res = client.post("/api/auth/register", json={
        "cedula": "11111111",
        "nombre": "Bad Role",
        "rol": "SuperAdmin",
        "password": "secure123",
    })
    assert res.status_code == 400


def test_login_success(client):
    client.post("/api/auth/register", json={
        "cedula": "87654321",
        "nombre": "Login User",
        "rol": "Confeccion",
        "password": "pass123",
    })
    res = client.post("/api/auth/login", json={
        "cedula": "87654321",
        "password": "pass123",
    })
    assert res.status_code == 200
    data = res.get_json()
    assert "access_token" in data
    assert data["user"]["rol"] == "Confeccion"


def test_login_invalid_credentials(client):
    res = client.post("/api/auth/login", json={
        "cedula": "nonexistent",
        "password": "wrong",
    })
    assert res.status_code == 401


def test_login_inactive_user(client, app):
    with app.app_context():
        user = User(cedula="99999999", nombre="Inactive", rol="Diseno", password_hash="$2b$12$dummy", activo=False)
        db.session.add(user)
        db.session.commit()

    res = client.post("/api/auth/login", json={
        "cedula": "99999999",
        "password": "anything",
    })
    assert res.status_code == 401


def test_logout(client):
    client.post("/api/auth/register", json={
        "cedula": "logout_test",
        "nombre": "Logout User",
        "rol": "Administrador",
        "password": "pass123",
    })
    login_res = client.post("/api/auth/login", json={
        "cedula": "logout_test",
        "password": "pass123",
    })
    token = login_res.get_json()["access_token"]

    res = client.post("/api/auth/logout", headers={"Authorization": f"Bearer {token}"})
    assert res.status_code == 200

    res2 = client.get("/api/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert res2.status_code == 401


def test_me_endpoint(client):
    client.post("/api/auth/register", json={
        "cedula": "me_test",
        "nombre": "Me User",
        "rol": "Diseno",
        "password": "pass123",
    })
    login_res = client.post("/api/auth/login", json={
        "cedula": "me_test",
        "password": "pass123",
    })
    token = login_res.get_json()["access_token"]

    res = client.get("/api/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert res.status_code == 200
    assert res.get_json()["user"]["cedula"] == "me_test"
