from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required

from src.backend.extensions import db
from src.backend.models.garment import TipoPrenda, Componente, Talla, ComponenteTalla

garments_bp = Blueprint("garments", __name__, url_prefix="/api/garments")


# --- TipoPrenda CRUD ---

@garments_bp.route("/tipos-prenda", methods=["POST"])
@jwt_required()
def create_tipo_prenda():
    data = request.get_json()
    if not data or "nombre" not in data:
        return jsonify({"error": "nombre requerido"}), 400
    tp = TipoPrenda(nombre=data["nombre"], descripcion=data.get("descripcion"))
    db.session.add(tp)
    db.session.commit()
    return jsonify({"tipo_prenda": tp.to_dict()}), 201


@garments_bp.route("/tipos-prenda", methods=["GET"])
@jwt_required()
def list_tipos_prenda():
    tipos = TipoPrenda.query.all()
    return jsonify({"tipos_prenda": [t.to_dict() for t in tipos]}), 200


@garments_bp.route("/tipos-prenda/<int:tp_id>", methods=["GET"])
@jwt_required()
def get_tipo_prenda(tp_id):
    tp = TipoPrenda.query.get(tp_id)
    if not tp:
        return jsonify({"error": "Tipo de prenda no encontrado"}), 404
    return jsonify({
        "tipo_prenda": tp.to_dict(),
        "componentes": [c.to_dict() for c in tp.componentes],
    }), 200


# --- Componente CRUD ---

@garments_bp.route("/componentes", methods=["POST"])
@jwt_required()
def create_componente():
    data = request.get_json()
    if not data or not all(k in data for k in ("nombre", "tipo", "tipo_prenda_id")):
        return jsonify({"error": "nombre, tipo, tipo_prenda_id requeridos"}), 400
    comp = Componente(
        nombre=data["nombre"],
        tipo=data["tipo"],
        largo=data.get("largo"),
        ancho=data.get("ancho"),
        tipo_prenda_id=data["tipo_prenda_id"],
    )
    db.session.add(comp)
    db.session.commit()
    return jsonify({"componente": comp.to_dict()}), 201


@garments_bp.route("/componentes", methods=["GET"])
@jwt_required()
def list_componentes():
    tipo_prenda_id = request.args.get("tipo_prenda_id", type=int)
    q = Componente.query
    if tipo_prenda_id:
        q = q.filter_by(tipo_prenda_id=tipo_prenda_id)
    return jsonify({"componentes": [c.to_dict() for c in q.all()]}), 200


# --- Componente-Talla Association ---

@garments_bp.route("/componentes/<int:comp_id>/tallas", methods=["POST"])
@jwt_required()
def add_talla_to_componente(comp_id):
    data = request.get_json()
    if not data or "talla_id" not in data:
        return jsonify({"error": "talla_id requerido"}), 400
    existing = ComponenteTalla.query.filter_by(
        componente_id=comp_id, talla_id=data["talla_id"]
    ).first()
    if existing:
        return jsonify({"error": "La talla ya esta asociada"}), 409
    ct = ComponenteTalla(componente_id=comp_id, talla_id=data["talla_id"])
    db.session.add(ct)
    db.session.commit()
    return jsonify({"message": "Talla asociada exitosamente"}), 201


@garments_bp.route("/componentes/<int:comp_id>/tallas/<int:talla_id>", methods=["DELETE"])
@jwt_required()
def remove_talla_from_componente(comp_id, talla_id):
    ct = ComponenteTalla.query.filter_by(
        componente_id=comp_id, talla_id=talla_id
    ).first()
    if not ct:
        return jsonify({"error": "Asociacion no encontrada"}), 404
    db.session.delete(ct)
    db.session.commit()
    return jsonify({"message": "Talla desasociada exitosamente"}), 200


# --- Talla CRUD ---

@garments_bp.route("/tallas", methods=["POST"])
@jwt_required()
def create_talla():
    data = request.get_json()
    if not data or "nombre" not in data:
        return jsonify({"error": "nombre requerido"}), 400
    talla = Talla(nombre=data["nombre"], orden=data.get("orden", 0))
    db.session.add(talla)
    db.session.commit()
    return jsonify({"talla": talla.to_dict()}), 201


@garments_bp.route("/tallas", methods=["GET"])
@jwt_required()
def list_tallas():
    tallas = Talla.query.order_by(Talla.orden).all()
    return jsonify({"tallas": [t.to_dict() for t in tallas]}), 200


@garments_bp.route("/tallas/<int:talla_id>", methods=["DELETE"])
@jwt_required()
def delete_talla(talla_id):
    talla = Talla.query.get(talla_id)
    if not talla:
        return jsonify({"error": "Talla no encontrada"}), 404
    db.session.delete(talla)
    db.session.commit()
    return jsonify({"message": "Talla eliminada"}), 200
