# Práctica 11-12: Pruebas, validación y presentación del sistema de automatización

## 1. Objetivo
Integrar todos los componentes del proyecto integrador (topologías GNS3, scripts en Python, inventario JSON y API REST en Flask), implementar manejadores controlados de errores HTTP y validar las operaciones CRUD mediante pruebas funcionales y de error en Postman.

## 2. Mejoras implementadas en el manejo de errores (`src/api/app.py`)
Se incorporaron manejadores globales (`@app.errorhandler`) y validaciones en los endpoints para evitar respuestas HTML por defecto y devolver mensajes JSON claros:
* **`400 Bad Request`:** Detecta cuerpos con sintaxis JSON corrupta (`BadRequest`) o ausencia de campos obligatorios (`nombre`, `tipo`, `ip`, `estado`).
* **`404 Not Found`:** Informa cuando se consulta, actualiza o elimina un identificador de dispositivo inexistente o una ruta inválida.
* **`405 Method Not Allowed`:** Responde de forma controlada cuando se envía un verbo HTTP no soportado por el endpoint (ej. `DELETE` sobre `/api/dispositivos`).
* **`500 Internal Server Error`:** Captura excepciones inesperadas del servidor.

## 3. Tabla de pruebas y resultados en Postman

| No. | Prueba | Método y Endpoint | Resultado esperado | Resultado obtenido | Clasificación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | Consultar dispositivos | `GET /api/dispositivos` | `200 OK` | `200 OK` (lista completa en JSON) | Exitosa |
| **2** | Consultar dispositivo existente | `GET /api/dispositivos/1` | `200 OK` | `200 OK` (objeto de `Router-R1`) | Exitosa |
| **3** | Registrar dispositivo | `POST /api/dispositivos` | `201 Created` | `201 Created` (registro persistido en JSON) | Exitosa |
| **4** | Actualizar dispositivo | `PUT /api/dispositivos/4` | `200 OK` | `200 OK` (campos actualizados en JSON) | Exitosa |
| **5** | Eliminar dispositivo | `DELETE /api/dispositivos/4` | `200 OK` | `200 OK` (registro eliminado del archivo) | Exitosa |
| **6** | Consultar dispositivo inexistente | `GET /api/dispositivos/99` | `404 Not Found` | `404 Not Found` (`"Dispositivo no encontrado"`) | Exitosa |
| **7** | Registrar información incompleta | `POST /api/dispositivos` | `400 Bad Request` | `400 Bad Request` (indica campo faltante) | Exitosa |
| **8** | Enviar JSON inválido | `POST /api/dispositivos` | `400 Bad Request` | `400 Bad Request` (`@app.errorhandler(BadRequest)`) | Corregida tras ajuste |
| **9** | Utilizar método no permitido | `DELETE /api/dispositivos` | `405 Method Not Allowed` | `405 Method Not Allowed` (`@app.errorhandler(405)`) | Corregida tras ajuste |

## 4. Guion de demostración del proyecto integrador
1. **Infraestructura simulada (GNS3):** Presentación de las topologías en GNS3 con routers Cisco IOSv (`R1`, `R2`), switches (`S1`) y el *Network Automation Container* (`NetworkAutomation-1`).
2. **Automatización con Python:** Ejecución de los scripts de `src/practica_06/` para configurar interfaces y enrutamiento vía Telnet sin intervención manual.
3. **Gestión de información:** Revisión de `data/dispositivos.json` y ejecución de `python -m unittest discover -s tests -v` (9 pruebas aprobadas).
4. **API REST con Flask:** Arranque de `python src/api/app.py` explicando las rutas CRUD.
5. **Pruebas con Postman:** Ejecución en vivo de `GET`, `POST` y prueba de error `404` / `400` desde la colección *Proyecto Integrador - Automatización de Redes*.

## 5. Evidencias
* `evidencias/01-get-todos.png`: Consulta general (`200 OK`).
* `evidencias/02-post-crear.png`: Registro de nuevo dispositivo (`201 Created`).
* `evidencias/03-put-delete.png`: Actualización y eliminación (`200 OK`).
* `evidencias/04-errores-http.png`: Manejo controlado de errores `400`, `404` y `405`.

## 6. Conclusiones

A lo largo del proyecto integrador y de la asignatura de Automatización de Infraestructura Digital I aprendimos a conectar la administración tradicional de redes con el desarrollo moderno de software. Partiendo de topologías simuladas en GNS3, pasamos de configurar routers manualmente línea por línea a automatizar tareas mediante scripts en Python, estructurar el inventario de equipos en formato JSON, validar la lógica de negocio con pruebas unitarias (`unittest`) y finalmente exponer toda esa gestión a través de una API REST desarrollada con Flask. Validar los endpoints con Postman e incorporar manejo controlado de errores (`400`, `404` y `405`) permitió comprobar que el sistema es robusto, predecible y capaz de responder con mensajes claros ante solicitudes incorrectas, dejando una base sólida que en el futuro puede escalarse hacia conexiones seguras con SSH (Netmiko/NAPALM), bases de datos relacionales y una interfaz web gráfica.