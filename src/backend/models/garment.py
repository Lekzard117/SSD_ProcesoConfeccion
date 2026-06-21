from src.backend.extensions import db


class TipoPrenda(db.Model):
    __tablename__ = "tipos_prenda"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    descripcion = db.Column(db.Text)

    componentes = db.relationship("Componente", backref="tipo_prenda", cascade="all, delete-orphan")

    def to_dict(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "descripcion": self.descripcion,
        }


class Talla(db.Model):
    __tablename__ = "tallas"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(20), nullable=False, unique=True)
    orden = db.Column(db.Integer, default=0)

    def to_dict(self):
        return {"id": self.id, "nombre": self.nombre, "orden": self.orden}


class Componente(db.Model):
    __tablename__ = "componentes"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    tipo = db.Column(db.String(20), nullable=False)
    largo = db.Column(db.Float)
    ancho = db.Column(db.Float)
    tipo_prenda_id = db.Column(db.Integer, db.ForeignKey("tipos_prenda.id"), nullable=False)

    tallas = db.relationship("Talla", secondary="componentes_tallas", backref="componentes")

    def to_dict(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "tipo": self.tipo,
            "largo": self.largo,
            "ancho": self.ancho,
            "tipo_prenda_id": self.tipo_prenda_id,
        }


class ComponenteTalla(db.Model):
    __tablename__ = "componentes_tallas"

    id = db.Column(db.Integer, primary_key=True)
    componente_id = db.Column(db.Integer, db.ForeignKey("componentes.id"), nullable=False)
    talla_id = db.Column(db.Integer, db.ForeignKey("tallas.id"), nullable=False)

    __table_args__ = (db.UniqueConstraint("componente_id", "talla_id"),)
