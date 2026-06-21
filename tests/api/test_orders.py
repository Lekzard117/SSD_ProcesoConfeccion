import pytest


def test_create_tipo_prenda(client, auth_headers):
    res = client.post("/api/garments/tipos-prenda", json={
        "nombre": "Camisa",
        "descripcion": "Camisa de vestir manga larga",
    }, headers=auth_headers)
    assert res.status_code == 201
    assert res.get_json()["tipo_prenda"]["nombre"] == "Camisa"


def test_list_tipos_prenda(client, auth_headers, sample_tipo_prenda):
    res = client.get("/api/garments/tipos-prenda", headers=auth_headers)
    assert res.status_code == 200
    assert len(res.get_json()["tipos_prenda"]) >= 1


def test_create_talla(client, auth_headers):
    res = client.post("/api/garments/tallas", json={
        "nombre": "M", "orden": 2,
    }, headers=auth_headers)
    assert res.status_code == 201
    assert res.get_json()["talla"]["nombre"] == "M"


def test_list_tallas(client, auth_headers, sample_talla):
    res = client.get("/api/garments/tallas", headers=auth_headers)
    assert res.status_code == 200
    assert len(res.get_json()["tallas"]) >= 1


def test_create_componente(client, auth_headers, sample_tipo_prenda):
    res = client.post("/api/garments/componentes", json={
        "nombre": "Manga",
        "tipo": "Tela",
        "tipo_prenda_id": sample_tipo_prenda["id"],
        "largo": 60.0,
        "ancho": 20.0,
    }, headers=auth_headers)
    assert res.status_code == 201
    assert res.get_json()["componente"]["nombre"] == "Manga"


def test_list_componentes_by_prenda(client, auth_headers, sample_componente, sample_tipo_prenda):
    res = client.get(f"/api/garments/componentes?tipo_prenda_id={sample_tipo_prenda['id']}", headers=auth_headers)
    assert res.status_code == 200
    assert len(res.get_json()["componentes"]) >= 1


def test_componente_talla_association(client, auth_headers, sample_componente, sample_talla):
    res = client.post(
        f"/api/garments/componentes/{sample_componente['id']}/tallas",
        json={"talla_id": sample_talla["id"]},
        headers=auth_headers,
    )
    assert res.status_code == 201


def test_create_order(client, auth_headers, sample_tipo_prenda, sample_talla):
    res = client.post("/api/orders", json={
        "detalles": [{
            "tipo_prenda_id": sample_tipo_prenda["id"],
            "talla_id": sample_talla["id"],
            "cantidad_objetivo": 100,
        }],
    }, headers=auth_headers)
    assert res.status_code == 201
    data = res.get_json()
    assert data["orden"]["estado"] == "Activa"
    assert len(data["orden"]["detalles"]) == 1


def test_list_orders(client, auth_headers, sample_order):
    res = client.get("/api/orders", headers=auth_headers)
    assert res.status_code == 200
    assert len(res.get_json()["ordenes"]) >= 1


def test_get_order(client, auth_headers, sample_order):
    order_id = sample_order["id"]
    res = client.get(f"/api/orders/{order_id}", headers=auth_headers)
    assert res.status_code == 200
    assert res.get_json()["orden"]["id"] == order_id
