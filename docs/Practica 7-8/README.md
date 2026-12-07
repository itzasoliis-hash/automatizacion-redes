# Práctica 7-8: Gestión de datos, API REST y pruebas unitarias

## 1. Objetivo de la actividad

Organizar y representar la información de los dispositivos de red del proyecto integrador mediante formatos estandarizados (JSON). Desarrollar funciones en Python para la lectura, consulta y validación de dicha información (`src/gestion_datos.py`), verificar su funcionamiento mediante pruebas unitarias utilizando el módulo `unittest` y diseñar los recursos y endpoints de una API REST encargada de administrar la infraestructura de red.

---

## 2. Descripción de los datos utilizados

Se recuperó el inventario de los equipos virtuales configurados en las topologías de GNS3 y se almacenó en el archivo `data/dispositivos.json`.

| ID | Nombre | Tipo | Dirección IP | Estado | Función en la topología |
|:---:|:---|:---|:---|:---:|:---|
| **1** | Router-R1 | Router | `192.168.6.70` | Activo | Enrutamiento principal y acceso de administración |
| **2** | Switch-S1 | Switch | `10.1.1.3` | Activo | Conmutación de red LAN y enlaces troncales |
| **3** | Router-R2 | Router | `10.10.1.2` | Inactivo | Enrutamiento remoto punto a punto |

---

## 3. Comparación de formatos de datos: JSON, YAML y XML

| Formato | Características principales | Ventajas y desventajas |
|:---|:---|:---|
| **JSON** | Formato ligero basado en pares clave-valor y arreglos (`{}` y `[]`). | Se integra de forma nativa con Python mediante `import json`, es un estándar en las API REST, fácil de leer y procesar. |
| **YAML** | Formato legible orientado a configuración que utiliza indentación mediante espacios. | Es fácil de interpretar por las personas y se utiliza en herramientas como Ansible y Docker. Sin embargo, es sensible a errores de indentación. |
| **XML** | Lenguaje de marcado estructurado mediante etiquetas de apertura y cierre (`<etiqueta>`). | Permite estructurar y validar información compleja, aunque resulta más extenso y requiere mayor cantidad de caracteres para representar los mismos datos. |

**Elección para el proyecto:**

Se seleccionó **JSON** como formato principal debido a su integración nativa con los diccionarios y las listas de Python, sin necesidad de instalar librerías externas. Además, es ampliamente utilizado en el intercambio de información mediante API REST y frameworks como Flask.

Los archivos de ejemplo se encuentran disponibles en:

`docs/practica-07/formatos-datos/`

---

## 4. Descripción de las funciones desarrolladas (`src/gestion_datos.py`)

Se desarrollaron tres funciones principales para administrar la información de los dispositivos de red:

### 4.1. `cargar_dispositivos(ruta)`

- **Parámetro de entrada:** Ruta (`str` o `Path`) del archivo JSON.
- **Proceso:** Abre el archivo en modo lectura utilizando codificación UTF-8 y convierte su contenido a estructuras de datos de Python mediante `json.load()`.
- **Valor de retorno:** Una lista de diccionarios que contiene los dispositivos registrados.

### 4.2. `buscar_dispositivo(dispositivos, identificador)`

- **Parámetros de entrada:** Lista de diccionarios `dispositivos` e identificador numérico (`int`) del equipo.
- **Proceso:** Recorre la lista y compara el valor de la clave `"id"` de cada dispositivo con el identificador solicitado.
- **Valor de retorno:** El diccionario correspondiente al dispositivo encontrado o `None` si no existe coincidencia.

### 4.3. `validar_dispositivo(dispositivo)`

- **Parámetro de entrada:** Diccionario `dispositivo` que contiene la información de un equipo de red.
- **Proceso:** Comprueba que existan los campos obligatorios (`nombre`, `tipo`, `ip` y `estado`), que sus valores sean cadenas de texto (`str`) y que no estén vacíos ni contengan únicamente espacios en blanco mediante el método `strip()`.
- **Valor de retorno:** `True` si el dispositivo cumple con las condiciones de validación o `False` en caso contrario.

---

## 5. Pruebas unitarias (`tests/test_gestion_datos.py`)

Se implementaron **9 pruebas unitarias** utilizando el módulo estándar `unittest` y archivos temporales mediante `tempfile`, con la finalidad de comprobar el funcionamiento de las funciones desarrolladas sin modificar los datos originales del proyecto.

### 5.1. Descripción de las pruebas

1. **`test_buscar_dispositivo_existente`:** Comprueba que la búsqueda mediante el ID `1` devuelva correctamente el diccionario correspondiente a `Router-R1`.

2. **`test_buscar_dispositivo_inexistente`:** Verifica que la búsqueda de un identificador inexistente (`99`) devuelva `None`.

3. **`test_validar_dispositivo_correcto`:** Confirma que un diccionario completo y con los tipos de datos correspondientes obtenga un resultado `True`.

4. **`test_validar_dispositivo_incompleto`:** Comprueba que un dispositivo al que le falta un campo obligatorio (`estado`) sea rechazado.

5. **`test_cargar_dispositivos`:** Verifica la lectura de información desde un archivo JSON temporal, comprobando la cantidad y el contenido de los dispositivos cargados.

6. **`test_validar_nombre_vacio`:** Comprueba que se rechace un dispositivo cuyo nombre contenga únicamente espacios en blanco (`"   "`).

7. **`test_validar_ip_vacia`:** Verifica que un dispositivo con la dirección IP vacía (`""`) no supere la validación.

8. **`test_validar_campo_tipo_incorrecto`:** Comprueba que se rechace un dispositivo cuando uno de sus campos de texto recibe un valor numérico (`19216815`).

9. **`test_validar_estado_nulo`:** Verifica que un dispositivo cuyo estado tenga el valor `None` sea rechazado.

### 5.2. Comando de ejecución

Para ejecutar las pruebas unitarias desde la terminal de Visual Studio Code, se utiliza el siguiente comando:

```bash
python -m unittest discover -s tests -v
```

Este comando permite descubrir y ejecutar automáticamente las pruebas contenidas en el directorio `tests`, mostrando los resultados individuales de cada una.

---

## 6. Fundamentos de API REST

### 6.1. Conceptos principales

- **API (Interfaz de Programación de Aplicaciones):** Conjunto de reglas y definiciones que permite que dos o más componentes de software se comuniquen e intercambien información.

- **REST (Representational State Transfer):** Estilo de arquitectura para servicios web que utiliza los métodos estándar del protocolo HTTP y mantiene una comunicación sin estado (*stateless*).

- **Recurso:** Representa una entidad que puede ser consultada o administrada dentro de un sistema, por ejemplo, un dispositivo de red.

- **Endpoint:** Es la ruta URL específica mediante la cual se accede a un recurso de la API, por ejemplo, `/api/dispositivos`.

- **Protocolo HTTP (solicitud y respuesta):** La solicitud (*request*) es enviada por el cliente e incluye el método HTTP, la URL, los encabezados y, cuando corresponde, un cuerpo con información JSON. La respuesta (*response*) es enviada por el servidor e incluye los datos solicitados o el resultado de la operación, acompañado de un código de estado HTTP.

- **Códigos de estado HTTP:** Son códigos numéricos de tres dígitos que indican el resultado de una solicitud. Algunos ejemplos son:
  - `200 OK`: Solicitud procesada correctamente.
  - `201 Created`: Recurso creado exitosamente.
  - `400 Bad Request`: Solicitud incorrecta o con datos inválidos.
  - `404 Not Found`: Recurso solicitado no encontrado.
  - `500 Internal Server Error`: Error interno del servidor.

### 6.2. Relación de los métodos HTTP con el proyecto

| Método HTTP | Operación | Aplicación en el proyecto |
|:---:|:---|:---|
| **GET** | Consultar | Obtener la lista completa de dispositivos o consultar uno específico mediante su ID. |
| **POST** | Crear | Registrar un nuevo dispositivo validado dentro del inventario JSON. |
| **PUT** | Actualizar | Modificar los datos de un dispositivo existente, como su dirección IP o estado. |
| **DELETE** | Eliminar | Dar de baja o eliminar un dispositivo del registro mediante su ID. |

---

## 7. Diseño de los endpoints de la API (`/api/dispositivos`)

Se propone la siguiente estructura de endpoints para administrar los dispositivos de red mediante los métodos HTTP correspondientes:

| Método HTTP | Endpoint | Información que recibe | Operación que realiza | Respuesta esperada | Códigos HTTP |
|:---:|:---|:---|:---|:---|:---|
| **GET** | `/api/dispositivos` | Ninguna. Puede recibir parámetros opcionales en la URL. | Carga y consulta todos los dispositivos almacenados en `dispositivos.json`. | Arreglo JSON con todos los dispositivos registrados. | `200 OK` |
| **GET** | `/api/dispositivos/<id>` | Identificador numérico `<id>` en la URL. | Busca el dispositivo correspondiente mediante `buscar_dispositivo()`. | Objeto JSON del dispositivo encontrado o mensaje de error. | `200 OK`, `404 Not Found` |
| **POST** | `/api/dispositivos` | Objeto JSON en el cuerpo de la solicitud con los campos `nombre`, `tipo`, `ip` y `estado`. | Valida los campos mediante `validar_dispositivo()`, asigna un nuevo ID y guarda el dispositivo en el archivo JSON. | Objeto JSON del dispositivo creado con su nuevo ID. | `201 Created`, `400 Bad Request` |
| **PUT** | `/api/dispositivos/<id>` | Identificador `<id>` en la URL y objeto JSON con los datos que se actualizarán. | Localiza el dispositivo mediante su ID, valida los datos y actualiza el registro correspondiente. | Objeto JSON actualizado o mensaje de error si el ID no existe o los datos son inválidos. | `200 OK`, `400 Bad Request`, `404 Not Found` |
| **DELETE** | `/api/dispositivos/<id>` | Identificador numérico `<id>` en la URL. | Busca el dispositivo y lo elimina de la lista almacenada en el archivo JSON. | Mensaje JSON que confirma la eliminación del registro. | `200 OK`, `404 Not Found` |

**Nota:** Los endpoints descritos representan el diseño propuesto para la futura implementación de la API REST. Su funcionamiento dependerá de la integración con el servidor desarrollado mediante Flask.

---

## 8. Conclusiones

### Itzallana Johanna Solis Barron

La organización de los datos de los dispositivos de red mediante un formato estructurado como JSON permite que la información de la infraestructura sea legible, portátil y fácil de procesar de manera automatizada, evitando depender de valores escritos directamente dentro del código. Al comparar formatos como JSON, XML y YAML, se identificó que JSON ofrece una integración directa con los diccionarios y las listas de Python, además de ser ampliamente utilizado como estándar para el intercambio de información en las API REST.

Asimismo, el desarrollo de funciones para la lectura, búsqueda y validación de dispositivos permitió comprender la importancia de mantener la información organizada y verificar que los datos cumplan con los requisitos establecidos antes de utilizarlos. La implementación de pruebas unitarias mediante `unittest` fue fundamental para comprobar de manera individual el comportamiento de cada función, identificar posibles errores y asegurar que se rechacen datos incompletos, vacíos o con tipos incorrectos.

Finalmente, el diseño de los recursos y endpoints permitió comprender cómo se estructura una API REST y cómo los métodos HTTP (`GET`, `POST`, `PUT` y `DELETE`) facilitan la administración de los dispositivos de red. Estos conocimientos constituyen una base importante para la futura integración de las funciones desarrolladas con un servidor web mediante Flask y para la automatización de la gestión de la infraestructura de red.

---
