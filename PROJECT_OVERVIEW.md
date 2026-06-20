# Sistema de Gestión de Confección de Prendas de Vestir

## 1. Visión General del Proyecto

**Nombre del Proyecto:** Sistema de Control de Producción para Confección de Prendas

**Descripción:** El presente proyecto tiene como objetivo desarrollar un sistema de software como herramienta de control del proceso de confección de prendas de vestir. El sistema permitirá registrar el corte y cosido de componentes, y llevar un control actualizado de las cantidades producidas por talla.

**Propósito:** Digitalizar y optimizar el proceso de control de producción en talleres de confección, proporcionando una herramienta que permita a los operarios y supervisores tener una visibilidad en tiempo real del estado de avance de las órdenes de producción.

## 2. Alcance del Proyecto

**Incluye:**
- Gestión de órdenes de producción, especificando prendas y cantidades objetivo por talla.
- Registro de componentes cortados y prendas cosidas, con actualización automática de saldos.
- Visualización del progreso de confección por prenda y por talla.
- Gestión de usuarios y autenticación basada en roles (Administrador, Personal de Diseño, Personal de Confección).
- Cálculo automático de saldos pendientes y estado de avance.

**No Incluye (Fuera de Alcance):**
- Gestión de nómina o recursos humanos.
- Módulo de ventas o facturación.
- Integración con maquinaria de corte o costura.
- Análisis de costos de producción.

## 3. Objetivos del Proyecto

**Objetivo General:**
Desarrollar un sistema de control de producción que permita gestionar el proceso de confección de prendas de vestir, mejorando la precisión y eficiencia del registro de avances.

**Objetivos Específicos:**
1.  Proporcionar una interfaz simplista que permita registrar operaciones de corte y costura en menos de 3 clics.
2.  Asegurar que la actualización de cantidades y saldos sea inmediata (respuesta < 5 segundos).
3.  Garantizar una disponibilidad mínima del 99% durante la jornada laboral.
4.  Implementar un sistema de roles que restrinja las modificaciones a usuarios autorizados.
5.  Permitir la ejecución del sistema en dispositivos de bajo costo y en navegadores web.
6.  Mantener la flexibilidad para agregar nuevos tipos de prendas, tallas sin reprogramación compleja.

## 4. Tipo de Aplicación

**Aplicación Web (Cliente-Servidor) con interfaz de usuario basada en navegador.** La aplicación se ejecutará en un servidor central y será accesible desde dispositivos cliente (computadoras, tablets) a través de un navegador web.

**Justificación:** Esta decisión responde a los requisitos no funcionales de portabilidad (RNF006) y centralización de datos, permitiendo que múltiples operarios en diferentes ubicaciones (dentro del taller) accedan al sistema simultáneamente.

## 5. Arquitectura General

**Arquitectura Propuesta: Cliente-Servidor de tres capas.**

1.  **Capa de Presentación (Frontend):**
    *   Tecnología: JavaScript (Framework recomendado: React.js).
    *   Responsabilidad: Interfaz de usuario, interacción con el usuario, validación básica de datos.
    *   Se comunica con la Capa de Lógica de Negocio a través de una API RESTful (HTTPS).

2.  **Capa de Lógica de Negocio (Backend):**
    *   Tecnología: Node.js (con Express.js) con Python (Flask).
    *   Responsabilidad: Procesamiento de reglas de negocio, gestión de autenticación, cálculo de saldos, generación de reportes, lógica de módulos (Prendas, Componentes, Autenticación).
    *   Se comunica con la Capa de Datos a través de un ORM (Object-Relational Mapping).

3.  **Capa de Datos:**
    *   Tecnología: Base de datos relacional (PostgreSQL).
    *   Responsabilidad: Almacenamiento persistente de toda la información del sistema (usuarios, órdenes, prendas, componentes, tallas, estados).
    *   Se accede vía ODBC o mediante el ORM de la capa de lógica.

**Comunicación:**
*   Todas las comunicaciones entre capas se realizarán mediante el protocolo HTTPS para garantizar la seguridad de los datos.

## 6. Módulos Principales del Sistema (Identificados en el Modelado)

1.  **Módulo de Autenticación:**
    *   Registro e inicio de sesión de usuarios.
    *   Gestión de roles (Administrador, Personal de Diseño, Personal de Confección).
    *   Control de acceso a funcionalidades según el rol.

2.  **Módulo de Prendas:**
    *   Gestión de órdenes de producción.
    *   Registro de información técnica de prendas (largo, ancho, medidas) por talla.
    *   Registro de cantidades objetivo por talla.
    *   Visualización del progreso de confección (prendas cosidas vs. objetivo).
    *   Cálculo de saldo pendiente por prenda y talla.

3.  **Módulo de Componentes:**
    *   Registro de información técnica de componentes (mangas, delanteros, espaldas) por talla.
    *   Registro de la cantidad de componentes cortados.
    *   Visualización de la cantidad de componentes faltantes por prenda y talla.

## 7. Requisitos Principales de la Aplicación

### Requisitos Funcionales (Resumen):

| ID    | Descripción                                                                                     |
| :---- | :---------------------------------------------------------------------------------------------- |
| RF001 | Registrar orden de producción (prendas, cantidad objetivo por tallas).                          |
| RF002 | Registrar cantidad de componentes cortados de todas las tallas por su tipo.                    |
| RF003 | Registrar información técnica de componentes (largo, ancho, medidas) de todas las tallas.      |
| RF004 | Registrar cantidad de prendas cosidas por talla, actualizando el estado de avance.             |
| RF005 | Modificar la cantidad completada de un tipo de prenda de todas las tallas.                     |
| RF006 | Visualizar la cantidad de componentes faltantes de la talla de un tipo de prenda.              |
| RF007 | Visualizar la cantidad de prendas faltantes de la talla de un tipo de prenda.                  |
| RF008 | Calcular el saldo pendiente por confeccionar de todas las prendas.                             |
| RF009 | Mostrar el saldo pendiente por talla (meta - realizado).                                       |
| RF010 | Registrar usuarios por número de cédula.                                                       |
| RF011 | Permitir iniciar sesión según su rol asignado.                                                 |
| RF012 | Registrar información técnica de una prenda de vestir de todas las tallas (largo, ancho, medidas). |

### Requisitos No Funcionales (Resumen):

| ID     | Descripción                                                                                                                      |
| :----- | :------------------------------------------------------------------------------------------------------------------------------- |
| RNF001 | **Usabilidad:** Interfaz simplista que permita registrar operaciones en menos de 3 clics.                                        |
| RNF002 | **Rendimiento:** Actualización de cantidades y saldos en menos de 1 segundo.                                                     |
| RNF003 | **Disponibilidad:** 99% de disponibilidad durante la jornada laboral (6-8 horas).                                                |
| RNF004 | **Fiabilidad:** Recuperación del último estado sin pérdida de datos ante fallos de red o energía.                               |
| RNF005 | **Seguridad:** Solo administrador y personal de diseño pueden modificar cantidades de prendas y tallas.                         |
| RNF006 | **Portabilidad:** Ejecución en dispositivos de bajo costo y en navegador web.                                                     |
| RNF007 | **Mantenibilidad:** Permitir agregar nuevos tipos de prendas o tallas sin reprogramación compleja.                              |