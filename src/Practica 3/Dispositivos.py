# Práctica 3: Primer programa de Python para representar información de dispositivos
# Datos tomados de la Topología 2 de la Práctica 2 (GNS3): R1, R2 y S1.

dispositivos = [
    {
        "nombre": "R1",
        "tipo": "Router",
        "ip": "10.1.1.1",
        "loopback": "1.1.1.1",
        "interfaz": "GigabitEthernet0/0",
        "estado": "Activo",
        "fabricante": "Cisco",
        "modelo": "IOSv",
        "protocolo": "OSPF",
        "funcion": "Enrutamiento",
    },
    {
        "nombre": "R2",
        "tipo": "Router",
        "ip": "10.1.1.2",
        "loopback": "2.2.2.2",
        "interfaz": "GigabitEthernet0/0",
        "estado": "Activo",
        "fabricante": "Cisco",
        "modelo": "IOSv",
        "protocolo": "OSPF",
        "funcion": "Enrutamiento",
    },
    {
        "nombre": "S1",
        "tipo": "Switch multicapa",
        "ip": "10.1.1.3",
        "loopback": "N/A",
        "interfaz": "Vlan1",
        "estado": "Activo",
        "fabricante": "Cisco",
        "modelo": "IOSvL2",
        "protocolo": "N/A",
        "funcion": "Conectividad",
    },
]


def mostrar_dispositivo(dispositivo):
    """Muestra en pantalla la información de un dispositivo."""
    print("Nombre:", dispositivo["nombre"])
    print("Tipo:", dispositivo["tipo"])
    print("IP:", dispositivo["ip"])
    print("Loopback:", dispositivo["loopback"])
    print("Interfaz:", dispositivo["interfaz"])
    print("Estado:", dispositivo["estado"])
    print("Fabricante:", dispositivo["fabricante"])
    print("Modelo:", dispositivo["modelo"])
    print("Protocolo:", dispositivo["protocolo"])
    print("Función:", dispositivo["funcion"])


def buscar_dispositivo(nombre_buscado, lista):
    """Regresa el diccionario del dispositivo con ese nombre, o None si no existe."""
    for dispositivo in lista:
        if dispositivo["nombre"].lower() == nombre_buscado.lower():
            return dispositivo
    return None


# Mostrar todos los dispositivos y revisar su estado
print("=== INVENTARIO DE LA RED ===")
for dispositivo in dispositivos:
    mostrar_dispositivo(dispositivo)
    if dispositivo["estado"] == "Activo":
        print("El dispositivo está disponible.")
    else:
        print("El dispositivo requiere atención.")
    print("--------------------")

# RETO FINAL: buscar un dispositivo por nombre
nombre = input("Ingrese el nombre del dispositivo: ")
resultado = buscar_dispositivo(nombre, dispositivos)
if resultado is not None:
    print("Dispositivo encontrado:")
    mostrar_dispositivo(resultado)
else:
    print("Dispositivo no encontrado.")