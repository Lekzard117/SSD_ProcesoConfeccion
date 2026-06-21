import pytest
from src.backend.app import create_app
from src.backend.config import TestConfig
from src.backend.extensions import db as _db


@pytest.fixture
def app():
    app = create_app(TestConfig)
    with app.app_context():
        _db.create_all()
        yield app
        _db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def auth_headers(client):
    client.post("/api/auth/register", json={
        "cedula": "admin_orders",
        "nombre": "Admin",
        "rol": "Administrador",
        "password": "pass123",
    })
    res = client.post("/api/auth/login", json={
        "cedula": "admin_orders",
        "password": "pass123",
    })
    token = res.get_json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture
def sample_tipo_prenda(client, auth_headers):
    res = client.post("/api/garments/tipos-prenda", json={"nombre": "Pantalon"}, headers=auth_headers)
    return res.get_json()["tipo_prenda"]


@pytest.fixture
def sample_talla(client, auth_headers):
    res = client.post("/api/garments/tallas", json={"nombre": "L", "orden": 3}, headers=auth_headers)
    return res.get_json()["talla"]


@pytest.fixture
def sample_componente(client, auth_headers, sample_tipo_prenda):
    res = client.post("/api/garments/componentes", json={
        "nombre": "Delantero",
        "tipo": "Tela",
        "tipo_prenda_id": sample_tipo_prenda["id"],
    }, headers=auth_headers)
    return res.get_json()["componente"]


@pytest.fixture
def sample_order(client, auth_headers, sample_tipo_prenda, sample_talla):
    res = client.post("/api/orders", json={
        "detalles": [{
            "tipo_prenda_id": sample_tipo_prenda["id"],
            "talla_id": sample_talla["id"],
            "cantidad_objetivo": 50,
        }],
    }, headers=auth_headers)
    return res.get_json()["orden"]


@pytest.fixture
def sample_detalle(sample_order):
    return sample_order["detalles"][0]
