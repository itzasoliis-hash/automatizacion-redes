import json
import urllib.request
import urllib.error

BASE_URL = "http://127.0.0.1:5000/api/dispositivos"

def peticion(url, metodo="GET", datos=None):
    cuerpo = json.dumps(datos).encode("utf-8") if datos else None
    headers = {"Content-Type": "application/json"} if datos else {}
    req = urllib.request.Request(url, data=cuerpo, headers=headers, method=metodo)
    try:
        with urllib.request.urlopen(req) as resp:
            print(f"[{metodo} {url}] -> Código {resp.status}:", resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        print(f"[{metodo} {url}] -> Error {e.code}:", e.read().decode("utf-8"))

# 1. POST: Registrar nuevo dispositivo (ID 4)
peticion(BASE_URL, "POST", {
    "nombre": "Router-R3",
    "tipo": "Router",
    "ip": "192.168.1.5",
    "estado": "Activo"
})

# 2. PUT: Actualizar estado de Router-R3 a Inactivo
peticion(f"{BASE_URL}/4", "PUT", {
    "nombre": "Router-R3",
    "tipo": "Router",
    "ip": "192.168.1.5",
    "estado": "Inactivo"
})

# 3. GET: Consultar el dispositivo actualizado
peticion(f"{BASE_URL}/4", "GET")

# 4. DELETE: Eliminar el dispositivo 4
peticion(f"{BASE_URL}/4", "DELETE")

# 5. GET: Intentar consultar dispositivo eliminado (debe dar 404)
peticion(f"{BASE_URL}/4", "GET")