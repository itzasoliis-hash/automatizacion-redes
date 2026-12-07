# Práctica 7-8: Gestión de datos, API REST y pruebas unitarias

## 1. Objetivo de la actividad
Organizar y representar la información de los dispositivos de red del proyecto integrador mediante formatos estandarizados (JSON), desarrollar funciones en Python para su lectura, consulta y validación (`src/gestion_datos.py`), verificar su funcionamiento mediante pruebas unitarias con `unittest` y diseñar los recursos y endpoints de la API REST que administrará la infraestructura.

---

## 2. Descripción de los datos utilizados
Se recuperó el inventario de los equipos virtuales configurados en las topologías de GNS3 y se almacenó en `data/dispositivos.json`:

| ID | Nombre | Tipo | Dirección IP | Estado | Función en la topología |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | Router-R1 | Router | `192.168.6.70` | Activo | Enrutamiento principal y acceso de administración |
| **2** | Switch-S1 | Switch | `10.1.1.3` | Activo | Conmutación de red LAN y enlaces troncales |
| **3** | Router-R2 | Router | `10.10.1.2` | Inactivo | Enrutamiento remoto punto a punto |

---

## 3. Comparación de formatos de datos: JSON, YAML y XML

| Formato | Características principales | Ventajas y desventajas |
| :--- | :--- | :--- |
| **JSON** | Formato ligero basado en pares clave-valor y arreglos (`{}` y `[]`). | Nativo en Python (`import json`), estándar en APIs REST, muy rápido de parsear y fácil de leer. |
| **YAML** | Formato legible orientado a configuración basado en indentación por espacios. | Muy limpio para humanos (usado en Ansible y Docker), pero sensible a errores de tabulación/espacios. |
| **XML** | Lenguaje de marcado estructurado mediante etiquetas de apertura y cierre (`<etiqueta>`). | Muy robusto para validación de esquemas complejos, pero verboso y pesado para transmitir en APIs modernas. |

**Elección para el proyecto:** Se selecciona **JSON** como formato principal porque se integra de forma nativa con los diccionarios y listas de Python sin librerías externas y es el estándar utilizado por Flask y las APIs REST. *(Archivos de ejemplo disponibles en `docs/practica-07/formatos-datos/`)*.

---

## 4. Descripción de las funciones desarrolladas (`src/gestion_datos.py`)

* **`cargar_dispositivos(ruta)`:**
  * **Recibe:** La ruta (`str` o `Path`) hacia el archivo JSON.
  * **Proceso:** Abre el archivo en modo lectura con codificación UTF-8 y deserializa su contenido mediante `json.load()`.
  * **Devuelve:** Una lista de diccionarios con los dispositivos registrados.
* **`buscar_dispositivo(dispositivos, identificador)`:**
  * **Recibe:** La lista de diccionarios `dispositivos` y un `identificador` numérico (`int`).
  * **Proceso:** Recorre la lista comparando el valor de la clave `"id"` de cada elemento con el identificador solicitado.
  * **Devuelve:** El diccionario del dispositivo coincidente o `None` si no existe.
* **`validar_dispositivo(dispositivo)`:**
  * **Recibe:** Un diccionario `dispositivo` con los datos de un equipo.
  * **Proceso:** Verifica que existan los campos obligatorios (`nombre`, `tipo`, `ip`, `estado`), que todos sean cadenas de texto (`str`) y que no estén vacíos ni contengan solo espacios (`strip()`).
  * **Devuelve:** `True` si cumple todas las reglas o `False` en caso contrario.

---

## 5. Pruebas unitarias (`tests/test_gestion_datos.py`)

Se implementaron **9 pruebas unitarias** utilizando el módulo estándar `unittest` y archivos temporales (`tempfile`) para no alterar los datos reales del proyecto:

1. `test_buscar_dispositivo_existente`: Comprueba que la búsqueda por ID `1` retorne el diccionario de `Router-R1`.
2. `test_buscar_dispositivo_inexistente`: Verifica que buscar un ID inexistente (`99`) devuelva `None`.
3. `test_validar_dispositivo_correcto`: Confirma que un diccionario completo y con tipos válidos retorne `True`.
4. `test_validar_dispositivo_incompleto`: Verifica que falte un campo obligatorio (`estado`) retorne `False`.
5. `test_cargar_dispositivos`: Prueba la lectura desde un archivo JSON temporal validando longitud y contenido.
6. `test_validar_nombre_vacio`: Rechaza un dispositivo cuyo nombre contenga solo espacios en blanco (`"   "`).
7. `test_validar_ip_vacia`: Rechaza un dispositivo con dirección IP vacía (`""`).
8. `test_validar_campo_tipo_incorrecto`: Rechaza un dispositivo si un campo de texto recibe un número entero (`19216815`).
9. `test_validar_estado_nulo`: Rechaza un dispositivo cuyo estado sea `None`.

### Comando de ejecución y resultados
```bash
python -m unittest discover -s tests -v

---

6. Fundamentos de API RESTAPI (Interfaz de Programación de Aplicaciones): Conjunto de reglas y definiciones que permiten que dos componentes de software se comuniquen e intercambien datos entre sí.REST (Representational State Transfer): Estilo de arquitectura web sin estado (stateless) que utiliza los métodos estándar de HTTP para operar sobre recursos identificados mediante URLs.Recurso y Endpoint: Un recurso es cualquier entidad administrable del sistema (ej. un dispositivo de red), mientras que un endpoint es la ruta URL exacta donde se expone ese recurso (ej. /api/dispositivos).Protocolo HTTP (Solicitud vs. Respuesta): La solicitud (request) es enviada por el cliente indicando el método, la URL, encabezados y cuerpo JSON; la respuesta (response) es devuelta por el servidor con el resultado, los datos solicitados y un código de estado numérico.Códigos de estado HTTP: Números de tres dígitos que indican el resultado de la petición (200 OK, 201 Created, 400 Bad Request, 404 Not Found, 500 Internal Server Error).

---

Relación de métodos HTTP en el proyecto
Método HTTPOperaciónAplicación en el proyectoGETConsultarObtener la lista completa de dispositivos o consultar uno específico por su ID.POSTCrearRegistrar un nuevo dispositivo validado dentro del inventario JSON.PUTActualizarModificar los datos (como IP o estado) de un dispositivo existente.DELETEEliminarDar de baja o eliminar un dispositivo del registro por su ID.

---

7. Diseño de los Endpoints de la API (/api/dispositivos)MétodoEndpointInformación que recibeOperación que realizaRespuesta esperadaCódigos HTTPGET/api/dispositivosNinguna (parámetros opcionales en URL).Carga y lista todos los dispositivos almacenados en dispositivos.json.Arreglo JSON con todos los dispositivos registrados.200 OKGET/api/dispositivos/<id>Identificador numérico <id> en la URL (ej. /1).Busca el dispositivo con ese ID mediante buscar_dispositivo().Objeto JSON del dispositivo encontrado o mensaje de error.200 OK, 404 Not FoundPOST/api/dispositivosObjeto JSON en el cuerpo (body) con nombre, tipo, ip y estado.Valida los campos con validar_dispositivo(), asigna nuevo ID y guarda en JSON.Objeto JSON del dispositivo creado con su nuevo ID asignado.201 Created, 400 Bad RequestPUT/api/dispositivos/<id><id> en la URL y objeto JSON con los campos a actualizar en el cuerpo.Localiza el dispositivo por ID, valida los nuevos datos y actualiza el registro.Objeto JSON actualizado o error si el ID no existe / datos inválidos.200 OK, 400 Bad Request, 404 Not FoundDELETE/api/dispositivos/<id>Identificador numérico <id> en la URL (ej. /1).Busca el dispositivo por ID y lo remueve de la lista persistida en JSON.Mensaje JSON confirmando la eliminación del registro.200 OK, 404 Not Found

---

8. ConclusionesItzallana Johanna Solis Barron:Organizar los datos de los dispositivos de red en un formato estructurado como JSON permite que la información de la infraestructura sea legible, portátil y fácil de procesar de forma automatizada sin depender de valores escritos directamente dentro del código. Frente a otros formatos como XML o YAML, JSON ofrece una integración directa con los diccionarios y listas de Python y constituye el estándar de comunicación para construir una API REST, la cual se diferencia de una API tradicional por seguir las convenciones sin estado del protocolo HTTP sobre recursos y endpoints bien definidos. Implementar pruebas unitarias con unittest antes de construir el servidor web en Flask demostró ser fundamental para validar de manera aislada que nuestras funciones de lectura, búsqueda y validación rechazan datos vacíos o con tipos incorrectos, evitando fallos en cadena cuando se integren en una aplicación más grande.