from flask import Blueprint, request, jsonify
from flask_jwt_extended import (
    create_access_token,
    jwt_required,
    get_jwt_identity,
    get_jwt,
)
import bcrypt

from src.backend.extensions import db, blacklist
from src.backend.models.user import User

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")

VALID_ROLES = {"Administrador", "Diseno", "Confeccion"}


@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json()
    if not data:
        return jsonify({"error": "Request body required"}), 400

    cedula = data.get("cedula", "").strip()
    nombre = data.get("nombre", "").strip()
    rol = data.get("rol", "").strip()
    password = data.get("password", "")

    if not all([cedula, nombre, rol, password]):
        return jsonify({"error": "Todos los campos son obligatorios"}), 400

    if rol not in VALID_ROLES:
        return jsonify({"error": f"Rol invalido. Validos: {', '.join(sorted(VALID_ROLES))}"}), 400

    if User.query.filter_by(cedula=cedula).first():
        return jsonify({"error": "La cedula ya esta registrada"}), 409

    password_hash = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
    user = User(cedula=cedula, nombre=nombre, rol=rol, password_hash=password_hash)
    db.session.add(user)
    db.session.commit()

    return jsonify({"message": "Usuario registrado exitosamente", "user": user.to_dict()}), 201


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    if not data:
        return jsonify({"error": "Request body required"}), 400

    cedula = data.get("cedula", "").strip()
    password = data.get("password", "")

    if not cedula or not password:
        return jsonify({"error": "Cedula y contrasena requeridas"}), 400

    user = User.query.filter_by(cedula=cedula).first()
    if not user:
        return jsonify({"error": "Credenciales invalidas"}), 401

    if not user.activo:
        return jsonify({"error": "Credenciales invalidas"}), 401

    if not bcrypt.checkpw(password.encode(), user.password_hash.encode()):
        return jsonify({"error": "Credenciales invalidas"}), 401

    access_token = create_access_token(
        identity=str(user.id),
        additional_claims={"rol": user.rol, "nombre": user.nombre, "cedula": user.cedula},
    )
    return jsonify({"access_token": access_token, "user": user.to_dict()}), 200


@auth_bp.route("/logout", methods=["POST"])
@jwt_required()
def logout():
    jti = get_jwt()["jti"]
    blacklist.add(jti)
    return jsonify({"message": "Sesion cerrada exitosamente"}), 200


@auth_bp.route("/logout_all", methods=["POST"])
@jwt_required()
def logout_all():
    jti = get_jwt()["jti"]
    blacklist.add(jti)
    return jsonify({"message": "Sesion cerrada exitosamente"}), 200


@auth_bp.route("/me", methods=["GET"])
@jwt_required()
def me():
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)
    if not user:
        return jsonify({"error": "Usuario no encontrado"}), 404
    return jsonify({"user": user.to_dict()}), 200
