
Este archivo describe la arquitectura tentativa y el proceso de negocio central (BPMN).

```markdown
# Modelo de Arquitectura y Procesos

La arquitectura propuesta se compone de los siguientes módulos o componentes, que residen en el servidor:

1.  **Módulo de Autenticación (`AuthComponent`):**
    *   **Responsabilidad:** Gestionar el registro, inicio de sesión, y autorización basada en roles (Admin, Diseño, Confección).
    *   **Interfaces:** Proporciona API para login, logout, y verificación de roles.

2.  **Módulo de Gestión de Prendas (`PrendaComponent`):**
    *   **Responsabilidad:** Gestionar el ciclo de vida de las órdenes de producción, la información técnica de las prendas (RF003, RF012), y el cálculo de saldos (RF008, RF009).
    *   **Interfaces:** API para crear/actualizar órdenes, consultar progreso, y modificar cantidades objetivo (solo para roles autorizados).

3.  **Módulo de Gestión de Componentes (`ComponenteComponent`):**
    *   **Responsabilidad:** Gestionar el registro de componentes (RF002), su información técnica, y las cantidades cortadas.
    *   **Interfaces:** API para registrar corte de componentes y consultar faltantes (RF006).

4.  **Módulo de Registro de Producción (`ProduccionComponent`):**
    *   **Responsabilidad:** Centralizar el registro de todas las actividades de producción (corte y costura) para mantener un historial y actualizar los saldos.
    *   **Interfaces:** API para registrar eventos de producción.

5.  **Base de Datos (`Database`):**
    *   **Responsabilidad:** Almacenamiento persistente de todos los datos.
    *   **Interfaces:** Acceso a través de ODBC/ORM desde los componentes de lógica de negocio.

**Comunicación:** Los componentes del servidor se comunican a través de llamadas internas a métodos o servicios. El cliente (Frontend) se comunica con todos los componentes del servidor a través de una API RESTful unificada.

1.  **Nodo Servidor:**
    *   Ejecuta el **Servidor Web** (ej. Nginx) que actúa como proxy inverso y sirve archivos estáticos.
    *   Ejecuta el **Servidor de Aplicaciones** (ej. Node.js / Python) donde residen todos los componentes de lógica de negocio.
    *   Ejecuta el **Sistema de Gestión de Base de Datos** (ej. PostgreSQL).

2.  **Nodos Cliente:**
    *   Dispositivos del usuario (PC, tablet) con un **Navegador Web** (ej. Chrome, Firefox) que accede a la aplicación a través de HTTPS.
    *   No requieren instalación de software adicional, cumpliendo con el requisito de portabilidad (RNF006).


Este diagrama modela el proceso central de confección que el sistema automatiza.

**Proceso:** Gestión de Orden de Producción y Confección

**Descripción del Proceso:**
1.  **Inicio:** El proceso comienza cuando el Personal de Diseño crea una nueva Orden de Producción.
2.  **Planificación:** Se definen las prendas, tallas y cantidades objetivo para la orden.
3.  **Producción de Componentes (Corte):** El Personal de Confección registra el corte de los componentes necesarios.
4.  **Condición de Flujo (Regla de Negocio):** "¿Se ha alcanzado la cantidad objetivo de componentes para la talla?"
    *   **Sí (Cantidad suficiente):** Se procede al cosido de las prendas.
    *   **No (Cantidad insuficiente):** Se requiere continuar con el corte de más componentes (vuelve al paso 3).
5.  **Producción de Prendas (Costura):** El Personal de Confección registra el cosido de las prendas completas.
6.  **Condición de Flujo (Regla de Negocio):** "¿Se ha alcanzado la cantidad objetivo de prendas para la orden?"
    *   **Sí (Orden completada):** Se finaliza el proceso.
    *   **No (Orden pendiente):** Se requiere continuar con la producción de más prendas (vuelve al paso 5).
7.  **Fin:** La orden de producción se marca como completada.