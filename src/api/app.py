import json
from pathlib import Path
from flask import Flask, jsonify, request
from werkzeug.exceptions import BadRequest

app = Flask(__name__)

# Ruta al inventario JSON
RUTA_DATOS = Path(__file__).resolve().parents[2] / "data" / "dispositivos.json"


def cargar_dispositivos():
    """Lee los dispositivos almacenados en JSON."""
    with RUTA_DATOS.open("r", encoding="utf-8") as archivo:
        return json.load(archivo)


def guardar_dispositivos(dispositivos):
    """Guarda los cambios en el archivo JSON."""
    with RUTA_DATOS.open("w", encoding="utf-8") as archivo:
        json.dump(dispositivos, archivo, indent=4, ensure_ascii=False)


# --- Manejadores de errores controlados ---
@app.errorhandler(BadRequest)
def manejar_json_invalido(error):
    return jsonify({
        "error": "Solicitud incorrecta",
        "mensaje": "El cuerpo de la petición no contiene un formato JSON válido"
    }), 400


@app.errorhandler(404)
def manejar_ruta_no_encontrada(error):
    return jsonify({
        "error": "Recurso no encontrado",
        "mensaje": "La ruta o el identificador solicitado no existe en la API"
    }), 404


@app.errorhandler(405)
def manejar_metodo_no_permitido(error):
    return jsonify({
        "error": "Método no permitido",
        "mensaje": "El método HTTP utilizado no está permitido para este endpoint"
    }), 405


@app.errorhandler(500)
def manejar_error_interno(error):
    return jsonify({
        "error": "Error interno del servidor",
        "mensaje": "Ocurrió un problema inesperado al procesar la solicitud"
    }), 500


# --- Endpoints de la API ---
@app.route("/", methods=["GET"])
def inicio():
    return jsonify({
        "mensaje": "API de automatizacion de redes",
        "estado": "Funcionando"
    }), 200


@app.route("/api/dispositivos", methods=["GET"])
def obtener_dispositivos():
    dispositivos = cargar_dispositivos()
    return jsonify(dispositivos), 200


@app.route("/api/dispositivos/<int:id>", methods=["GET"])
def obtener_dispositivo(id):
    dispositivos = cargar_dispositivos()
    for dispositivo in dispositivos:
        if dispositivo["id"] == id:
            return jsonify(dispositivo), 200
    return jsonify({
        "error": "Dispositivo no encontrado",
        "mensaje": f"No existe un dispositivo con el identificador {id}"
    }), 404


@app.route("/api/dispositivos", methods=["POST"])
def agregar_dispositivo():
    nuevo = request.get_json()
    if not isinstance(nuevo, dict):
        return jsonify({
            "error": "Solicitud incorrecta",
            "mensaje": "Se requiere un objeto JSON válido"
        }), 400

    campos = ["nombre", "tipo", "ip", "estado"]
    for campo in campos:
        if campo not in nuevo:
            return jsonify({
                "error": "Solicitud incorrecta",
                "mensaje": f"Los campos nombre, tipo, ip y estado son obligatorios (falta: {campo})"
            }), 400
        if not isinstance(nuevo[campo], str) or not nuevo[campo].strip():
            return jsonify({
                "error": "Solicitud incorrecta",
                "mensaje": f"El campo '{campo}' debe ser texto y no puede estar vacío"
            }), 400

    dispositivos = cargar_dispositivos()
    nuevo["id"] = max([d["id"] for d in dispositivos], default=0) + 1
    dispositivos.append(nuevo)
    guardar_dispositivos(dispositivos)

    return jsonify({
        "mensaje": "Dispositivo registrado correctamente",
        "dispositivo": nuevo
    }), 201


@app.route("/api/dispositivos/<int:id>", methods=["PUT"])
def actualizar_dispositivo(id):
    datos = request.get_json()
    if not isinstance(datos, dict):
        return jsonify({
            "error": "Solicitud incorrecta",
            "mensaje": "Se requiere un objeto JSON válido"
        }), 400

    campos = ["nombre", "tipo", "ip", "estado"]
    for campo in campos:
        if campo not in datos:
            return jsonify({
                "error": "Solicitud incorrecta",
                "mensaje": f"Los campos nombre, tipo, ip y estado son obligatorios (falta: {campo})"
            }), 400
        if not isinstance(datos[campo], str) or not datos[campo].strip():
            return jsonify({
                "error": "Solicitud incorrecta",
                "mensaje": f"El campo '{campo}' debe ser texto y no puede estar vacío"
            }), 400

    dispositivos = cargar_dispositivos()
    for dispositivo in dispositivos:
        if dispositivo["id"] == id:
            dispositivo["nombre"] = datos["nombre"]
            dispositivo["tipo"] = datos["tipo"]
            dispositivo["ip"] = datos["ip"]
            dispositivo["estado"] = datos["estado"]
            guardar_dispositivos(dispositivos)
            return jsonify({
                "mensaje": "Dispositivo actualizado correctamente",
                "dispositivo": dispositivo
            }), 200

    return jsonify({
        "error": "Dispositivo no encontrado",
        "mensaje": f"No existe un dispositivo con el identificador {id}"
    }), 404


@app.route("/api/dispositivos/<int:id>", methods=["DELETE"])
def eliminar_dispositivo(id):
    dispositivos = cargar_dispositivos()
    for dispositivo in dispositivos:
        if dispositivo["id"] == id:
            dispositivos.remove(dispositivo)
            guardar_dispositivos(dispositivos)
            return jsonify({
                "mensaje": f"Dispositivo con ID {id} eliminado correctamente"
            }), 200

    return jsonify({
        "error": "Dispositivo no encontrado",
        "mensaje": f"No existe un dispositivo con el identificador {id}"
    }), 404


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)