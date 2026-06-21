# Sistema de Control de Producción para Confección de Prendas de Vestir

> **Mission**: `control-produccion-confeccion-01KVKHDE` · `software-dev`
> **Friendly Name**: Sistema de Control de Producción

## 1. Executive Summary

Sistema web que permite a talleres de confección digitalizar el control del proceso productivo. El MVP cubre tres módulos principales — Autenticación, Gestión de Prendas y Órdenes de Producción, y Gestión de Componentes — con registro de corte y costura, control de cantidades por talla, y cálculo automático de saldos. Está diseñado para operar en servidor local del taller, accesible desde navegadores web en dispositivos de bajo costo.

## 2. Actors & Roles

| Actor | Description |
|---|---|
| Administrador | Gestiona usuarios del sistema, asigna roles, tiene acceso completo a todas las funcionalidades |
| Personal de Diseño | Crea órdenes de producción, define prendas/tallas/componentes, modifica cantidades objetivo |
| Personal de Confección | Registra corte de componentes y costura de prendas, consulta progreso y saldos |

## 3. User Scenarios

### US-01: Inicio de sesión por rol
> Como Personal de Confección, quiero iniciar sesión con mi cédula y contraseña para acceder solo a las funciones que corresponden a mi rol.

**Acceptance Criteria:**
- El usuario ingresa cédula y contraseña en una pantalla de login
- El sistema valida credenciales y redirige al dashboard según el rol
- Si las credenciales son incorrectas, muestra un mensaje de error claro
- Si el usuario no existe, muestra mensaje de error sin revelar información sensible
- Administrador ve opciones de gestión de usuarios
- Personal de Diseño ve opciones de creación de órdenes y prendas
- Personal de Confección ve opciones de registro de producción

### US-02: Gestión de usuarios
> Como Administrador, quiero registrar, editar y desactivar usuarios del sistema para controlar quién tiene acceso.

**Acceptance Criteria:**
- Puedo registrar un nuevo usuario con cédula, nombre, rol y contraseña
- La cédula es única e irrepetible en el sistema
- Puedo cambiar el rol de un usuario existente
- Puedo desactivar un usuario sin eliminarlo (baja lógica)
- Los usuarios desactivados no pueden iniciar sesión
- La lista de usuarios muestra nombre, cédula, rol y estado

### US-03: Crear orden de producción
> Como Personal de Diseño, quiero crear una orden de producción especificando prendas, tallas y cantidades objetivo para iniciar el proceso de confección.

**Acceptance Criteria:**
- Puedo crear una orden con fecha y estado inicial "Activa"
- Puedo agregar una o más prendas a la orden
- Para cada prenda, puedo definir cantidades objetivo por talla de tipo: (S, M, L, XL, etc.) o tallas de valor numeico (2,4,6,8,10,12,14,16,18,20)
- El sistema asigna un ID único a la orden automáticamente
- La orden creada aparece en el listado de órdenes activas

### US-04: Registrar información técnica de prendas
> Como Personal de Diseño, quiero registrar las medidas técnicas (largo, ancho) de una prenda por talla para estandarizar la producción.

**Acceptance Criteria:**
- Puedo seleccionar una prenda existente o crear una nueva
- Para cada talla de la prenda, puedo registrar largo y ancho
- Las medidas se almacenan asociadas a la combinación prenda + talla
- Puedo consultar las medidas técnicas de cualquier prenda

### US-05: Definir componentes de una prenda
> Como Personal de Diseño, quiero definir qué componentes (mangas, delanteros, espaldas, etc.) conforman cada prenda para que el Personal de Confección registre el corte.

**Acceptance Criteria:**
- Puedo asociar uno o más componentes a un tipo de prenda
- Cada componente tiene nombre y tipo (Tela, Forro)
- Puedo registrar información técnica (largo, ancho, tipo) por componente y talla
- La lista de componentes de una prenda es visible desde el detalle de la prenda

### US-06: Registrar corte de componentes
> Como Personal de Confección, quiero registrar la cantidad de componentes cortados para actualizar el inventario de piezas disponibles.

**Acceptance Criteria:**
- Selecciono una orden activa y una prenda de esa orden
- Selecciono el componente y la talla que se cortó
- Ingreso la cantidad cortada
- El sistema actualiza el saldo de componentes disponibles
- El registro queda en el historial de producción con fecha y hora

### US-07: Registrar costura de prendas
> Como Personal de Confección, quiero registrar las prendas cosidas para actualizar el avance de la orden de producción.

**Acceptance Criteria:**
- Selecciono una orden activa y una prenda de esa orden
- Selecciono la talla y la cantidad cosida
- El sistema verifica que hay suficientes componentes cortados para esa talla
- El sistema actualiza el saldo de prendas cosidas
- El registro queda en el historial de producción con fecha y hora

### US-08: Consultar progreso de orden
> Como Personal de Confección o Diseño, quiero ver el progreso de una orden para saber cuánto falta por producir.

**Acceptance Criteria:**
- Visualizo el listado de todas las órdenes con su estado (Activa, Completada, Cancelada)
- Al seleccionar una orden, veo por prenda y talla: objetivo, producido, saldo pendiente
- Veo componentes faltantes por prenda y talla
- Los saldos se calculan automáticamente: Pendiente = Objetivo - Producido

### US-09: Calcular saldos automáticamente
> Como cualquier usuario del taller, quiero que los saldos se actualicen automáticamente al registrar producción para no tener que hacer cálculos manuales.

**Acceptance Criteria:**
- Al registrar corte de componentes, se actualiza el saldo de componentes disponibles
- Al registrar costura, se actualiza el saldo de prendas cosidas
- El saldo pendiente se calcula como: CantidadObjetivo - CantidadProducida
- La actualización ocurre inmediatamente después del registro

### US-10: Modificar cantidades completadas
> Como Personal de Diseño, quiero corregir cantidades registradas por error para mantener los datos precisos.

**Acceptance Criteria:**
- Puedo modificar la cantidad completada de una prenda de todas las tallas
- Solo Personal de Diseño y Administrador pueden modificar cantidades
- La modificación queda registrada en el historial
- Los saldos se recalculan automáticamente tras la modificación

## 4. Functional Requirements

| ID | Description | Status | Acceptance Criteria |
|---|---|---|---|
| FR-001 | El sistema debe permitir el registro de usuarios con cédula, nombre, rol y contraseña | Approved | US-02 |
| FR-002 | El sistema debe permitir iniciar sesión con cédula y contraseña, redirigiendo según el rol | Approved | US-01 |
| FR-003 | El sistema debe restringir el acceso a funcionalidades según el rol del usuario | Approved | US-01 |
| FR-004 | El sistema debe permitir crear órdenes de producción con prendas, tallas y cantidades objetivo | Approved | US-03 |
| FR-005 | El sistema debe permitir registrar información técnica (largo, ancho) de prendas por talla | Approved | US-04 |
| FR-006 | El sistema debe permitir asociar componentes a un tipo de prenda con nombre y tipo | Approved | US-05 |
| FR-007 | El sistema debe permitir registrar información técnica de componentes por talla | Approved | US-05 |
| FR-008 | El sistema debe permitir registrar la cantidad de componentes cortados | Approved | US-06 |
| FR-009 | El sistema debe permitir registrar la cantidad de prendas cosidas por talla | Approved | US-07 |
| FR-010 | El sistema debe calcular y mostrar el saldo pendiente por prenda y talla | Approved | US-08, US-09 |
| FR-011 | El sistema debe mostrar los componentes faltantes de una prenda por talla | Approved | US-08 |
| FR-012 | El sistema debe permitir modificar cantidades completadas (solo Diseño y Admin) | Approved | US-10 |
| FR-013 | El sistema debe mantener un historial de registros de producción con fecha y hora | Approved | US-06, US-07 |
| FR-014 | El sistema debe permitir desactivar usuarios sin eliminarlos (baja lógica) | Approved | US-02 |
| FR-015 | El sistema debe listar órdenes con su estado (Activa, Completada, Cancelada) | Approved | US-08 |

## 5. Non-Functional Requirements

| ID | Description | Threshold | Status |
|---|---|---|---|
| NFR-001 | El sistema debe funcionar en navegadores web estándar sin instalación de software adicional | Compatible con Chrome, Firefox, Edge | Approved |
| NFR-002 | El sistema debe ejecutarse en dispositivos de bajo costo | Funcional en hardware básico de taller | Approved |
| NFR-003 | El sistema debe estar disponible durante la jornada laboral (6-10 horas) | 99% disponibilidad en horario laboral | Approved |
| NFR-004 | El sistema debe recuperar el último estado sin pérdida de datos ante fallos de red o energía | Recuperación automática al reiniciar | Approved |
| NFR-005 | La interfaz debe permitir registrar operaciones con pocos clics | Máximo 3 clics para registrar corte o costura | Approved |
| NFR-006 | La interfaz del sistema debe estar en español | Toda la UI en español | Approved |

## 6. Constraints

| ID | Description | Status |
|---|---|---|
| C-001 | El sistema se despliega en un servidor local del taller, no en la nube | Approved |
| C-002 | El MVP no incluye facturación, nómina, ni ventas | Approved |
| C-003 | El MVP no requiere integración con maquinaria de corte o costura | Approved |
| C-004 | La base de datos debe ser relacional | Approved |
| C-005 | Solo Administrador y Personal de Diseño pueden modificar cantidades objetivo | Approved |

## 7. Domain Language

| Term | Definition | Synonyms to avoid |
|---|---|---|
| Orden de Producción | Solicitud de fabricación de un conjunto de prendas con cantidades objetivo | Pedido, Lote, Orden de trabajo |
| TipoPrenda | Modelo de prenda de vestir (Camisa, Pantalón, etc.) | Prenda, Artículo |
| Componente | Parte o pieza que compone una prenda (Manga, Delantero, Espalda) | Pieza, Parte, Insumo |
| Talla | Variante de tamaño de una prenda (S, M, L, XL) (2,4,6,8,10,12,14,16,18,20)| Medida, Tamaño |
| Saldo | Cálculo derivado: Pendiente = Objetivo - Producido | Restante, Faltante |
| RegistroProducción | Evento de corte o costura con fecha y cantidad | Movimiento, Transacción |

## 8. Key Entities

- **Usuario**: cédula (ID), nombre, rol (Administrador, Personal_Diseño, Personal_Confección), contraseña, activo
- **OrdenProduccion**: ID, fechaCreación, estado (Activa, Completada, Cancelada)
- **DetalleOrden**: ID, ordenProducción, tipoPrenda, talla, cantidadObjetivo, cantidadProducida
- **TipoPrenda**: ID, nombre, descripción, informaciónTécnica (largo, ancho)
- **Talla**: ID, nombre (S, M, L, XL) o (2,4,6,8,10,12,14,16,18,20), orden
- **Componente**: ID, nombre, tipo (Tela, Forro), informaciónTécnica, tipoPrenda
- **RegistroProduccion**: ID, fecha, cantidad, tipoRegistro (Corte, Costura), detalleOrden, componente

## 9. Success Criteria

| Criterion | Measure |
|---|---|
| Usuarios de los 3 roles pueden iniciar sesión y acceder a sus funciones | 100% de los flujos de autenticación funcionan correctamente |
| Personal de Diseño puede crear una orden de producción con prendas, tallas y componentes en menos de 5 pasos | Flujo completo verificable |
| Personal de Confección puede registrar corte/costura en máximo 3 clics | Verificado por prueba de usabilidad |
| Los saldos se actualizan inmediatamente tras cada registro de producción | Verificación visual tras cada operación |
| El sistema funciona completamente en un servidor local con PostgreSQL | Despliegue local exitoso |

## 10. Assumptions

- El taller tiene al menos un administrador que configurará los usuarios iniciales
- Las tallas se definen como parte de la configuración inicial del sistema
- Los componentes se definen por tipo de prenda y son fijos para ese tipo
- No se requiere sincronización offline ni modo desconectado
- La red local del taller es estable durante la jornada laboral

## 11. Out of Scope (MVP)

- Módulo de reportes avanzados o dashboard gráfico
- Integración con impresoras de etiquetas o códigos de barras
- Notificaciones en tiempo real (email, SMS)
- Aplicación móvil nativa
- API pública para terceros
- Auditoría detallada de cambios en configuración
- Gestión de múltiples talleres o sucursales