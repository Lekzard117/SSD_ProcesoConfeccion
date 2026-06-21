from src.backend.extensions import db


class RegistroProduccion(db.Model):
    __tablename__ = "registros_produccion"

    id = db.Column(db.Integer, primary_key=True)
    fecha = db.Column(db.DateTime, server_default=db.func.now())
    cantidad = db.Column(db.Integer, nullable=False)
    tipo_registro = db.Column(db.String(20), nullable=False)
    detalle_orden_id = db.Column(db.Integer, db.ForeignKey("detalles_orden.id"), nullable=False)
    componente_id = db.Column(db.Integer, db.ForeignKey("componentes.id"), nullable=True)
    creado_por_id = db.Column(db.Integer, db.ForeignKey("usuarios.id"), nullable=False)

    detalle_orden = db.relationship("DetalleOrden")
    componente = db.relationship("Componente")
    creado_por = db.relationship("User")

    __table_args__ = (
        db.Index("idx_registro_detalle", "detalle_orden_id"),
        db.Index("idx_registro_componente", "componente_id"),
        db.Index("idx_registro_tipo", "tipo_registro"),
    )

    def to_dict(self):
        return {
            "id": self.id,
            "fecha": self.fecha.isoformat() if self.fecha else None,
            "cantidad": self.cantidad,
            "tipo_registro": self.tipo_registro,
            "detalle_orden_id": self.detalle_orden_id,
            "componente_id": self.componente_id,
            "creado_por_id": self.creado_por_id,
        }
