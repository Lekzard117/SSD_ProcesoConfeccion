# Data Model

This section describes the primary domain entities and their relationships. The model follows the business requirements outlined in the specification and is implemented as a set of SQLAlchemy models in the `backend/src/models/` package.

## Entities

### User
- `id` (integer, primary key)
- `cedula` (string, unique, required)
- `nombre` (string, required)
- `rol` (enum: `ADMIN`, `DISENO`, `CONFECCION`)
- `password_hash` (string, required)
- `activo` (boolean, default `true`)
- `created_at` (datetime)
- `updated_at` (datetime)

**Relationships**:
- `User` → `OrdenProduccion` (one-to-many, creator)
- `User` → `RegistroProduccion` (one-to-many, creator)

### OrdenProduccion
- `id` (integer, primary key)
- `fecha_creacion` (date, default `current_date`)
- `estado` (enum: `ACTIVA`, `COMPLETADA`, `CANCELADA`)
- `creado_por` (foreign key → `User.id`)
- `created_at` (datetime)
- `updated_at` (datetime)

**Relationships**:
- `OrdenProduccion` → `DetalleOrden` (one-to-many)

### DetalleOrden
- `id` (integer, primary key)
- `orden_id` (foreign key → `OrdenProduccion.id`)
- `tipo_prenda_id` (foreign key → `TipoPrenda.id`)
- `talla_id` (foreign key → `Talla.id`)
- `cantidad_objetivo` (integer, required, positive)
- `cantidad_producida` (integer, default `0`)
- `created_at` (datetime)
- `updated_at` (datetime)

**Derived Field**:
- `saldo_pendiente = cantidad_objetivo - cantidad_producida`

### TipoPrenda
- `id` (integer, primary key)
- `nombre` (string, required, unique)
- `descripcion` (text)
- `created_at` (datetime)
- `updated_at` (datetime)

**Relationships**:
- `TipoPrenda` → `Componente` (one-to-many)
- `TipoPrenda` → `DetalleOrden` (one-to-many)

### Talla
- `id` (integer, primary key)
- `nombre` (string, required, unique)
- `orden` (integer, sort order)
- `created_at` (datetime)
- `updated_at` (datetime)

### Componente
- `id` (integer, primary key)
- `nombre` (string, required)
- `tipo` (enum: `TELA`, `FORRO`, `OTRO`)
- `tipo_prenda_id` (foreign key → `TipoPrenda.id`)
- `talla_id` (foreign key → `Talla.id`)
- `largo` (decimal)
- `ancho` (decimal)
- `created_at` (datetime)
- `updated_at` (datetime)

### RegistroProduccion
- `id` (integer, primary key)
- `fecha` (datetime, default `now()`)
- `cantidad` (integer, required, positive)
- `tipo_registro` (enum: `CORTE`, `COSTURA`)
- `detalle_orden_id` (foreign key → `DetalleOrden.id`, nullable for CORTE)
- `componente_id` (foreign key → `Componente.id`, nullable for COSTURA)
- `created_by` (foreign key → `User.id`)
- `created_at` (datetime)

### Saldo (Derived / View)
- `id` (integer, primary key)
- `detalle_orden_id` (foreign key → `DetalleOrden.id`)
- `cantidad_objetivo`
- `cantidad_producida`
- `saldo_pendiente`
- `updated_at`

**Relationships**:
- `Saldo` → `DetalleOrden` (one-to-one)

## Invariants

- `cantidad_objetivo` must be positive.
- `cantidad_producida` must never exceed `cantidad_objetivo` without explicit override.
- `saldo_pendiente = cantidad_objetivo - cantidad_producida`.
- `RegistroProduccion` must reference either `DetalleOrden` or `Componente` depending on `tipo_registro`.
- `User.cedula` is unique and immutable.

## State Transitions

### OrdenProduccion.estado
- `ACTIVA` → `COMPLETADA` when all `DetalleOrden.saldo_pendiente == 0`
- `ACTIVA` → `CANCELADA` when explicitly cancelled by Admin/Diseño
- `COMPLETADA` and `CANCELADA` are terminal states

### RegistroProduccion.tipo_registro
- `CORTE`: increments component availability
- `COSTURA`: increments garment completion count
