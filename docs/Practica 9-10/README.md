# Práctica 9-10: Desarrollo de una API REST con Flask para la gestión de dispositivos de red

## 1. Objetivo de la API

Desarrollar una API REST funcional utilizando el framework Flask en Python, que permita administrar el inventario de dispositivos de red del proyecto integrador, almacenado en el archivo `data/dispositivos.json`.

La API implementa las operaciones CRUD completas (`GET`, `POST`, `PUT` y `DELETE`) mediante el intercambio de información en formato JSON, permitiendo consultar, registrar, actualizar y eliminar dispositivos de red.

## 2. Tecnologías utilizadas

- **Python 3:** Lenguaje principal de desarrollo.
- **Flask:** Microframework web utilizado para definir rutas, procesar solicitudes HTTP y generar respuestas en formato JSON.
- **JSON (`json` y `pathlib`):** Formato utilizado para el intercambio de datos y su almacenamiento local.
- **unittest:** Módulo estándar de Python utilizado para realizar pruebas unitarias y verificar el funcionamiento de las funcionalidades desarrolladas.

## 3. Estructura de archivos

```text
automatizacion-redes/
│
├── src/
│   ├── api/
│   │   └── app.py
│   ├── gestion_datos.py
│   └── probar_api.py
│
├── data/
│   └── dispositivos.json
│
├── tests/
│   └── test_gestion_datos.py
│
├── docs/
│   ├── practica-07/
│   ├── practica-08/
│   │   ├── README.md
│   │   └── evidencias/
│   └── practica-09-10/
│       ├── README.md
│       └── evidencias/
│
└── requirements.txt
```

## 4. Instalación y ejecución

### 4.1. Instalación de dependencias

Primero, se debe activar el entorno virtual del proyecto y posteriormente instalar las dependencias necesarias.

```bash
venv\Scripts\activate
pip install -r requirements.txt
```

### 4.2. Ejecución del servidor Flask

Para iniciar el servidor, ejecutar el siguiente comando desde la raíz del proyecto:

```bash
python src/api/app.py
```

El servidor quedará escuchando en la siguiente dirección local:

```text
http://127.0.0.1:5000/
```

## 5. Endpoints y operaciones CRUD

La API cuenta con los siguientes endpoints para administrar los dispositivos de red:

| Método HTTP | Endpoint | Operación CRUD | Descripción | Códigos HTTP |
|---|---|---|---|---|
| GET | `/` | Estado | Comprueba que el servidor Flask esté activo. | 200 OK |
| GET | `/api/dispositivos` | Read (Todos) | Devuelve la lista completa de dispositivos almacenados en `dispositivos.json`. | 200 OK |
| GET | `/api/dispositivos/<id>` | Read (Uno) | Busca y devuelve un dispositivo específico mediante su ID. | 200 OK, 404 Not Found |
| POST | `/api/dispositivos` | Create | Valida los campos recibidos, asigna un nuevo ID y guarda el registro en JSON. | 201 Created, 400 Bad Request |
| PUT | `/api/dispositivos/<id>` | Update | Actualiza los datos de un dispositivo existente. | 200 OK, 400 Bad Request, 404 Not Found |
| DELETE | `/api/dispositivos/<id>` | Delete | Elimina el dispositivo indicado por su ID y actualiza el archivo JSON. | 200 OK, 404 Not Found |

## 6. Ejemplos de solicitudes y respuestas

### 6.1. Consulta general (GET)

**Endpoint:**

```http
GET /api/dispositivos
```

**Respuesta (200 OK):**

```json
[
    {
        "id": 1,
        "nombre": "Router-R1",
        "tipo": "Router",
        "ip": "192.168.6.70",
        "estado": "Activo",
        "funcion": "Enrutamiento principal y acceso de administración"
    }
]
```

### 6.2. Registro de un dispositivo (POST)

**Endpoint:**

```http
POST /api/dispositivos
```

**Cuerpo de la solicitud (JSON):**

```json
{
    "nombre": "Router-R3",
    "tipo": "Router",
    "ip": "192.168.1.5",
    "estado": "Activo"
}
```

**Respuesta (201 Created):**

```json
{
    "mensaje": "Dispositivo registrado correctamente",
    "dispositivo": {
        "id": 4,
        "nombre": "Router-R3",
        "tipo": "Router",
        "ip": "192.168.1.5",
        "estado": "Activo"
    }
}
```

### 6.3. Error por recurso inexistente (GET)

**Endpoint:**

```http
GET /api/dispositivos/99
```

**Respuesta (404 Not Found):**

```json
{
    "error": "Dispositivo no encontrado"
}
```

## 7. Evidencias de ejecución

Las siguientes evidencias permiten comprobar el funcionamiento de la API REST y las pruebas realizadas durante el desarrollo.

| Archivo | Descripción |
|---|---|
| `01-flask-inicio.png` | Inicio del servidor Flask y comprobación de respuesta en `http://127.0.0.1:5000/`. |
| `02-get-dispositivos.png` | Consulta de dispositivos mediante el navegador y comprobación de respuestas HTTP 200 OK y 404 Not Found. |
| `03-pruebas-crud.png` | Ejecución de solicitudes POST, PUT y DELETE, así como la actualización del archivo `dispositivos.json`. |
| `04-pruebas-unitarias.png` | Ejecución exitosa de las nueve pruebas unitarias mediante el módulo `unittest`. |

> **Nota:** Las imágenes correspondientes a las evidencias deben almacenarse dentro de la carpeta `evidencias/` de esta práctica.

## 8. Conclusiones


En esta práctica utilizamos el framework Flask para transformar nuestro diseño teórico de una API REST en un servidor web funcional, capaz de administrar el inventario de dispositivos de red mediante el protocolo HTTP.

Implementamos las cuatro operaciones CRUD: GET para consultar registros, POST para crear nuevos dispositivos, PUT para actualizar su información y DELETE para eliminar registros existentes. De esta manera, logramos establecer una comunicación entre el cliente y la API mediante el intercambio de objetos estructurados en formato JSON.

Gracias a la serialización de datos y a la escritura directa sobre el archivo `data/dispositivos.json`, comprobamos que las modificaciones realizadas se mantienen almacenadas incluso después de reiniciar el servidor. Asimismo, conservamos las funcionalidades previamente desarrolladas y verificadas mediante nuestras pruebas unitarias.

Durante el desarrollo también trabajamos con la validación de campos obligatorios y la implementación de códigos de estado HTTP, como 200, 201, 400 y 404, permitiendo identificar correctamente el resultado de cada solicitud.

Finalmente, esta práctica nos permitió comprender la importancia de las API REST como herramientas de comunicación e integración entre diferentes aplicaciones y servicios. Su implementación representa un avance importante para nuestro proyecto integrador, ya que facilita futuras conexiones con clientes externos, herramientas como Postman e interfaces automatizadas para la gestión y administración de dispositivos de red.