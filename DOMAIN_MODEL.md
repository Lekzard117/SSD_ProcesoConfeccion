# Modelo de Dominio: Sistema de Gestión de Confección

## Descripción del Dominio

El dominio del problema se centra en la gestión del proceso de producción de prendas de vestir. Los conceptos clave son las **Prendas**, los **Componentes** que las conforman, las **Tallas**, las **Órdenes de Producción**, y los **Usuarios** que interactúan con el sistema.

## Identificación de Conceptos (Entidades Principales)

1.  **Usuario:**
    *   Representa a una persona que interactúa con el sistema.
    *   Atributos: ID (Cédula), Nombre, Rol (Administrador, Personal_Diseño, Personal_Confección), Credenciales (Contraseña).
    *   Relaciones: Un Usuario crea o modifica Órdenes, Prendas y Componentes.

2.  **OrdenProduccion:**
    *   Representa una solicitud de fabricación de un conjunto de prendas.
    *   Atributos: ID, FechaCreación, Estado (Activa, Completada, Cancelada).
    *   Relaciones: Una Orden de Producción contiene uno o varios **DetallesOrden**. Es creada por un Usuario (Personal de Diseño).

3.  **DetalleOrden:**
    *   Especifica qué prenda y en qué cantidad (por talla) se debe producir dentro de una orden.
    *   Atributos: ID, CantidadObjetivo.
    *   Relaciones: Pertenece a una **OrdenProduccion**, está asociado a un **TipoPrenda** y a una **Talla**.

4.  **TipoPrenda:**
    *   Define un modelo de prenda de vestir (ej. Camisa, Pantalón, Vestido).
    *   Atributos: ID, Nombre, Descripción, InformaciónTécnica (largo, ancho, medidas generales).
    *   Relaciones: Un TipoPrenda tiene uno o varios **Componentes** y puede tener múltiples **Tallas**.

5.  **Talla:**
    *   Define las variantes de tamaño de una prenda (ej. S, M, L, XL) o valores numericos enteros.
    *   Atributos: ID, Nombre (S, M, L, XL), Orden.
    *   Relaciones: Una Talla está asociada a muchos **DetallesOrden** y **Componentes**.

6.  **Componente:**
    *   Representa una parte o pieza que compone una prenda (ej. Manga, Delantero, Espalda).
    *   Atributos: ID, Nombre, Tipo (ej. Tela, Forro), InformaciónTécnica (largo, ancho, medidas específicas).
    *   Relaciones: Un Componente pertenece a un **TipoPrenda** y a una **Talla**.

7.  **RegistroProduccion:**
    *   Lleva el control de las unidades producidas (cortadas o cosidas).
    *   Atributos: ID, Fecha, Cantidad, TipoRegistro (Corte, Costura).
    *   Relaciones: Está asociado a un **DetalleOrden** (para prendas cosidas) o a muchos **Componente** (para componentes cortados).

8.  **Saldo:**
    *   Cálculo derivado: Pendiente = CantidadObjetivo - CantidadProducida (para una prenda o componente).
