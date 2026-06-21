from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from src.backend.extensions import db
from src.backend.models.orden import OrdenProduccion, DetalleOrden

orders_bp = Blueprint("orders", __name__, url_prefix="/api/orders")


@orders_bp.route("", methods=["POST"])
@jwt_required()
def create_order():
    data = request.get_json()
    if not data or "detalles" not in data:
        return jsonify({"error": "detalles requeridos"}), 400

    user_id = int(get_jwt_identity())
    orden = OrdenProduccion(creado_por_id=user_id)
    db.session.add(orden)
    db.session.flush()

    for det in data["detalles"]:
        if not all(k in det for k in ("tipo_prenda_id", "talla_id", "cantidad_objetivo")):
            db.session.rollback()
            return jsonify({"error": "Cada detalle requiere tipo_prenda_id, talla_id, cantidad_objetivo"}), 400
        detalle = DetalleOrden(
            orden_id=orden.id,
            tipo_prenda_id=det["tipo_prenda_id"],
            talla_id=det["talla_id"],
            cantidad_objetivo=det["cantidad_objetivo"],
        )
        db.session.add(detalle)

    db.session.commit()
    return jsonify({"orden": orden.to_dict()}), 201


@orders_bp.route("", methods=["GET"])
@jwt_required()
def list_orders():
    ordenes = OrdenProduccion.query.order_by(OrdenProduccion.fecha.desc()).all()
    return jsonify({"ordenes": [o.to_dict() for o in ordenes]}), 200


@orders_bp.route("/<int:order_id>", methods=["GET"])
@jwt_required()
def get_order(order_id):
    orden = OrdenProduccion.query.get(order_id)
    if not orden:
        return jsonify({"error": "Orden no encontrada"}), 404
    return jsonify({"orden": orden.to_dict()}), 200


@orders_bp.route("/<int:order_id>", methods=["PUT"])
@jwt_required()
def update_order(order_id):
    orden = OrdenProduccion.query.get(order_id)
    if not orden:
        return jsonify({"error": "Orden no encontrada"}), 404

    data = request.get_json()
    if "estado" in data:
        orden.estado = data["estado"]

    if "detalles" in data:
        DetalleOrden.query.filter_by(orden_id=orden.id).delete()
        for det in data["detalles"]:
            detalle = DetalleOrden(
                orden_id=orden.id,
                tipo_prenda_id=det["tipo_prenda_id"],
                talla_id=det["talla_id"],
                cantidad_objetivo=det["cantidad_objetivo"],
            )
            db.session.add(detalle)

    db.session.commit()
    return jsonify({"orden": orden.to_dict()}), 200
