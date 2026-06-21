from sqlalchemy import func

from src.backend.extensions import db
from src.backend.models.produccion import RegistroProduccion


def calcular_saldo_corte(detalle_orden_id, componente_id):
    total = db.session.query(func.coalesce(func.sum(RegistroProduccion.cantidad), 0)).filter(
        RegistroProduccion.detalle_orden_id == detalle_orden_id,
        RegistroProduccion.componente_id == componente_id,
        RegistroProduccion.tipo_registro == "CORTE",
    ).scalar()
    return int(total)


def calcular_saldo_costura(detalle_orden_id):
    total = db.session.query(func.coalesce(func.sum(RegistroProduccion.cantidad), 0)).filter(
        RegistroProduccion.detalle_orden_id == detalle_orden_id,
        RegistroProduccion.tipo_registro == "COSTURA",
    ).scalar()
    return int(total)


def componentes_cortados_para_detalle(detalle_orden_id):
    from src.backend.models.garment import Componente

    resultados = db.session.query(
        Componente.id,
        Componente.nombre,
        func.coalesce(func.sum(RegistroProduccion.cantidad), 0).label("total_cortado"),
    ).outerjoin(
        RegistroProduccion,
        db.and_(
            RegistroProduccion.componente_id == Componente.id,
            RegistroProduccion.detalle_orden_id == detalle_orden_id,
            RegistroProduccion.tipo_registro == "CORTE",
        ),
    ).group_by(Componente.id).all()

    return [
        {"componente_id": r.id, "componente_nombre": r.nombre, "total_cortado": int(r.total_cortado)}
        for r in resultados
    ]
