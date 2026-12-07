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