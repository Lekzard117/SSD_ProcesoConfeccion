import pytest


def test_registrar_corte(client, auth_headers, sample_detalle, sample_componente):
    res = client.post("/api/production/corte", json={
        "detalle_orden_id": sample_detalle["id"],
        "componente_id": sample_componente["id"],
        "cantidad": 50,
    }, headers=auth_headers)
    assert res.status_code == 201
    assert res.get_json()["registro"]["tipo_registro"] == "CORTE"


def test_registrar_corte_invalid_componente(client, auth_headers, sample_detalle):
    res = client.post("/api/production/corte", json={
        "detalle_orden_id": sample_detalle["id"],
        "componente_id": 99999,
        "cantidad": 50,
    }, headers=auth_headers)
    assert res.status_code == 404


def test_registrar_costura(client, auth_headers, sample_detalle, sample_componente):
    client.post("/api/production/corte", json={
        "detalle_orden_id": sample_detalle["id"],
        "componente_id": sample_componente["id"],
        "cantidad": 50,
    }, headers=auth_headers)

    res = client.post("/api/production/costura", json={
        "detalle_orden_id": sample_detalle["id"],
        "componente_id": sample_componente["id"],
        "cantidad": 20,
    }, headers=auth_headers)
    assert res.status_code == 201
    data = res.get_json()
    assert data["registro"]["tipo_registro"] == "COSTURA"
    assert data["saldo_pendiente"] >= 0


def test_costura_insufficient_saldo(client, auth_headers, sample_detalle, sample_componente):
    res = client.post("/api/production/costura", json={
        "detalle_orden_id": sample_detalle["id"],
        "componente_id": sample_componente["id"],
        "cantidad": 999,
    }, headers=auth_headers)
    assert res.status_code == 400
    assert "insuficiente" in res.get_json()["error"]


def test_consultar_saldo(client, auth_headers, sample_detalle, sample_componente):
    client.post("/api/production/corte", json={
        "detalle_orden_id": sample_detalle["id"],
        "componente_id": sample_componente["id"],
        "cantidad": 100,
    }, headers=auth_headers)

    res = client.get(f"/api/production/saldo/{sample_detalle['id']}", headers=auth_headers)
    assert res.status_code == 200
    data = res.get_json()
    assert data["cantidad_objetivo"] == sample_detalle["cantidad_objetivo"]
    assert len(data["componentes"]) >= 1


def test_stats(client, auth_headers, sample_detalle, sample_componente):
    client.post("/api/production/corte", json={
        "detalle_orden_id": sample_detalle["id"],
        "componente_id": sample_componente["id"],
        "cantidad": 30,
    }, headers=auth_headers)

    res = client.get("/api/production/stats", headers=auth_headers)
    assert res.status_code == 200
    assert "CORTE" in res.get_json()["stats"]


def test_historial(client, auth_headers, sample_detalle, sample_componente):
    client.post("/api/production/corte", json={
        "detalle_orden_id": sample_detalle["id"],
        "componente_id": sample_componente["id"],
        "cantidad": 10,
    }, headers=auth_headers)

    res = client.get(f"/api/production/historial?detalle_orden_id={sample_detalle['id']}", headers=auth_headers)
    assert res.status_code == 200
    assert len(res.get_json()["registros"]) >= 1


def test_order_auto_complete(client, auth_headers, sample_detalle, sample_componente, app):
    objetivo = sample_detalle["cantidad_objetivo"]
    client.post("/api/production/corte", json={
        "detalle_orden_id": sample_detalle["id"],
        "componente_id": sample_componente["id"],
        "cantidad": objetivo,
    }, headers=auth_headers)
    client.post("/api/production/costura", json={
        "detalle_orden_id": sample_detalle["id"],
        "componente_id": sample_componente["id"],
        "cantidad": objetivo,
    }, headers=auth_headers)

    from src.backend.models.orden import DetalleOrden, OrdenProduccion
    from src.backend.extensions import db
    detalle = db.session.get(DetalleOrden, sample_detalle["id"])
    orden = db.session.get(OrdenProduccion, detalle.orden_id)
    assert orden.estado == "Completada"
