from src.backend.extensions import db


class OrdenProduccion(db.Model):
    __tablename__ = "ordenes_produccion"

    id = db.Column(db.Integer, primary_key=True)
    fecha = db.Column(db.DateTime, server_default=db.func.now())
    estado = db.Column(db.String(20), default="Activa")
    creado_por_id = db.Column(db.Integer, db.ForeignKey("usuarios.id"), nullable=False)

    creado_por = db.relationship("User", backref="ordenes")
    detalles = db.relationship("DetalleOrden", backref="orden", cascade="all, delete-orphan")

    def to_dict(self):
        return {
            "id": self.id,
            "fecha": self.fecha.isoformat() if self.fecha else None,
            "estado": self.estado,
            "creado_por_id": self.creado_por_id,
            "detalles": [d.to_dict() for d in self.detalles],
        }


class DetalleOrden(db.Model):
    __tablename__ = "detalles_orden"

    id = db.Column(db.Integer, primary_key=True)
    orden_id = db.Column(db.Integer, db.ForeignKey("ordenes_produccion.id"), nullable=False)
    tipo_prenda_id = db.Column(db.Integer, db.ForeignKey("tipos_prenda.id"), nullable=False)
    talla_id = db.Column(db.Integer, db.ForeignKey("tallas.id"), nullable=False)
    cantidad_objetivo = db.Column(db.Integer, nullable=False)
    cantidad_producida = db.Column(db.Integer, default=0)

    tipo_prenda = db.relationship("TipoPrenda")
    talla = db.relationship("Talla")

    def to_dict(self):
        return {
            "id": self.id,
            "tipo_prenda_id": self.tipo_prenda_id,
            "tipo_prenda_nombre": self.tipo_prenda.nombre if self.tipo_prenda else None,
            "talla_id": self.talla_id,
            "talla_nombre": self.talla.nombre if self.talla else None,
            "cantidad_objetivo": self.cantidad_objetivo,
            "cantidad_producida": self.cantidad_producida,
        }
