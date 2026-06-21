from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from sqlalchemy import func

from src.backend.extensions import db
from src.backend.models.produccion import RegistroProduccion
from src.backend.models.orden import DetalleOrden
from src.backend.models.garment import Componente, ComponenteTalla
from src.backend.services.saldo import calcular_saldo_corte, calcular_saldo_costura, componentes_cortados_para_detalle

production_bp = Blueprint("production", __name__, url_prefix="/api/production")


@production_bp.route("/corte", methods=["POST"])
@jwt_required()
def registrar_corte():
    data = request.get_json()
    if not all(k in data for k in ("detalle_orden_id", "componente_id", "cantidad")):
        return jsonify({"error": "detalle_orden_id, componente_id, cantidad requeridos"}), 400

    detalle = DetalleOrden.query.get(data["detalle_orden_id"])
    if not detalle:
        return jsonify({"error": "Detalle de orden no encontrado"}), 404

    componente = Componente.query.get(data["componente_id"])
    if not componente:
        return jsonify({"error": "Componente no encontrado"}), 404

    if componente.tipo_prenda_id != detalle.tipo_prenda_id:
        return jsonify({"error": "El componente no pertenece al tipo de prenda del detalle"}), 400

    user_id = int(get_jwt_identity())
    registro = RegistroProduccion(
        cantidad=data["cantidad"],
        tipo_registro="CORTE",
        detalle_orden_id=data["detalle_orden_id"],
        componente_id=data["componente_id"],
        creado_por_id=user_id,
    )
    db.session.add(registro)
    db.session.commit()

    return jsonify({
        "message": "Corte registrado exitosamente",
        "registro": registro.to_dict(),
    }), 201


@production_bp.route("/costura", methods=["POST"])
@jwt_required()
def registrar_costura():
    data = request.get_json()
    if not all(k in data for k in ("detalle_orden_id", "cantidad")):
        return jsonify({"error": "detalle_orden_id, cantidad requeridos"}), 400

    detalle = DetalleOrden.query.get(data["detalle_orden_id"])
    if not detalle:
        return jsonify({"error": "Detalle de orden no encontrado"}), 404

    componente_id = data.get("componente_id")
    if not componente_id:
        return jsonify({"error": "componente_id requerido para validar saldo de corte"}), 400

    saldo_corte = calcular_saldo_corte(detalle.id, componente_id)
    if saldo_corte < data["cantidad"]:
        return jsonify({
            "error": "Saldo de corte insuficiente",
            "saldo_corte_disponible": saldo_corte,
            "solicitado": data["cantidad"],
        }), 400

    user_id = int(get_jwt_identity())
    registro = RegistroProduccion(
        cantidad=data["cantidad"],
        tipo_registro="COSTURA",
        detalle_orden_id=detalle.id,
        componente_id=componente_id,
        creado_por_id=user_id,
    )
    db.session.add(registro)

    detalle.cantidad_producida = (detalle.cantidad_producida or 0) + data["cantidad"]
    db.session.commit()

    pendiente = detalle.cantidad_objetivo - detalle.cantidad_producida
    if pendiente <= 0:
        from src.backend.models.orden import OrdenProduccion
        orden = OrdenProduccion.query.get(detalle.orden_id)
        if orden:
            all_done = all(
                d.cantidad_producida >= d.cantidad_objetivo
                for d in orden.detalles
            )
            if all_done:
                orden.estado = "Completada"
                db.session.commit()

    return jsonify({
        "message": "Costura registrada exitosamente",
        "registro": registro.to_dict(),
        "saldo_pendiente": max(0, detalle.cantidad_objetivo - detalle.cantidad_producida),
    }), 201


@production_bp.route("/saldo/<int:detalle_orden_id>", methods=["GET"])
@jwt_required()
def consultar_saldo(detalle_orden_id):
    detalle = DetalleOrden.query.get(detalle_orden_id)
    if not detalle:
        return jsonify({"error": "Detalle de orden no encontrado"}), 404

    componentes = componentes_cortados_para_detalle(detalle_orden_id)
    saldo_costura = calcular_saldo_costura(detalle_orden_id)
    pendiente = detalle.cantidad_objetivo - detalle.cantidad_producida

    return jsonify({
        "detalle_orden_id": detalle.id,
        "cantidad_objetivo": detalle.cantidad_objetivo,
        "cantidad_producida": detalle.cantidad_producida or 0,
        "saldo_pendiente": max(0, pendiente),
        "saldo_costura": saldo_costura,
        "componentes": componentes,
    }), 200


@production_bp.route("/stats", methods=["GET"])
@jwt_required()
def production_stats():
    orden_id = request.args.get("orden_id", type=int)

    query = db.session.query(
        RegistroProduccion.tipo_registro,
        func.count(RegistroProduccion.id).label("total_registros"),
        func.sum(RegistroProduccion.cantidad).label("total_cantidad"),
    )

    if orden_id:
        query = query.join(DetalleOrden).filter(DetalleOrden.orden_id == orden_id)

    query = query.group_by(RegistroProduccion.tipo_registro)
    results = query.all()

    stats = {r.tipo_registro: {"registros": int(r.total_registros), "cantidad": int(r.total_cantidad or 0)} for r in results}

    return jsonify({"stats": stats}), 200


@production_bp.route("/historial", methods=["GET"])
@jwt_required()
def historial():
    detalle_orden_id = request.args.get("detalle_orden_id", type=int)
    q = RegistroProduccion.query.order_by(RegistroProduccion.fecha.desc())
    if detalle_orden_id:
        q = q.filter_by(detalle_orden_id=detalle_orden_id)
    registros = q.limit(100).all()
    return jsonify({"registros": [r.to_dict() for r in registros]}), 200
