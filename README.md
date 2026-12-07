# Mi estación de automatización de redes

## 1. Datos del equipo
* **Integrantes:** Maria Fernanda Garcia Cano, Itzallana Johanna Solis Barron, Andrik Alexander Pino Herebia, Hector Hugo Dominguez Piña, Josue Diaz Muñoz[cite: 1]
* **Grupo:** 3IRI3V[cite: 1]
* **Materia:** Automatización de Infraestructura Digital I[cite: 1]
* **Fecha:** 17 de septiembre de 2026[cite: 1]

## 2. Propósito de la práctica
Preparar e instalar el entorno de desarrollo de software colaborativo y el laboratorio de redes virtuales para las prácticas de automatización[cite: 1].

## 3. Herramientas instaladas
* **Fase 1:** Python 3, Visual Studio Code, Entorno Virtual (`venv`)[cite: 1].
* **Fase 2:** Git, GitHub, Postman, OpenConnect, Docker[cite: 1].
* **Fase 3:** GNS3 GUI, VMware Workstation Pro, GNS3 VM e integración de GNS3 GUI con GNS3 VM[cite: 1].

## 4. Configuración realizada
Describe brevemente la configuración inicial (identidad de Git, creación del entorno virtual en Python, importación e integración de la GNS3 VM en VMware, etc.)[cite: 1].

## 5. Verificación del entorno
Explica cómo comprobaste que las herramientas funcionan correctamente (ejecución de `hola_mundo.py`, pruebas de versión de Git/Docker, estado en verde de la GNS3 VM)[cite: 1].

## 6. Estructura del repositorio
Describe la organización de carpetas creada (`src/`, `tests/`, `data/`, `docs/`) y enlaza o lista las capturas de evidencia guardadas en la carpeta `docs/`[cite: 1].

## Avance del proyecto integrador

### Práctica 1
Preparación de la estación de automatización de redes.
Estado: Completada.

### Práctica 2
Construcción de la red simulada en GNS3.
Estado: Completada.

### Práctica 3
Primer programa de Python para representar información de dispositivos.
Estado: Completada.

Se desarrolló un programa en Python capaz de representar y mostrar
información básica de los dispositivos de la infraestructura simulada.

Próximo paso:
Desarrollar programas que permitan procesar y automatizar información
relacionada con la infraestructura de red.

### Práctica 4
Exploración de comunidades, documentación y recursos de colaboración.

Estado: Completada.

Se identificaron y analizaron recursos de documentación
y comunidades relacionados con Python, GNS3 y la
automatización de redes.

Se organizó una base de conocimiento técnica para apoyar
la resolución de problemas durante las siguientes etapas
del proyecto integrador.

Próximo paso:
Continuar el desarrollo de programas en Python y utilizar
los recursos técnicos investigados para resolver problemas
durante su implementación.

### Práctica 5
Mi primer script en Python para la automatización de redes.
Estado: Completada.

Se construyó una topología en GNS3 integrando el Network Automation Container (NAC) y un router Cisco IOSv (`R1`), desarrollando el script `src/automatizacion_telnet.py` para configurar automáticamente las interfaces `Loopback 0`, `Loopback 1` y el protocolo OSPF vía Telnet.

Próximo paso:
Migrar hacia conexiones seguras mediante SSH utilizando bibliotecas especializadas de automatización de redes como Netmiko.

### Práctica 6
Más scripts en Python para la automatización de redes.
Estado: Completada.

Se construyeron y validaron tres escenarios de red distintos en GNS3 (comunicación punto a punto entre routers, red LAN e interconexión de dos segmentos LAN), desarrollando un script independiente para cada topología en `src/practica_06/` para automatizar la configuración de interfaces, gateways y consulta de tablas de enrutamiento vía Telnet.

Próximo paso:
Implementar conexiones seguras mediante SSH utilizando bibliotecas modernas de automatización de redes como Netmiko y NAPALM.


### Práctica 7-8
   Gestión de datos, API REST y pruebas unitarias.
   Estado: Completada.

   Se estructuró el inventario de dispositivos en `data/dispositivos.json`, se implementaron funciones de lectura, consulta y validación en `src/gestion_datos.py` respaldadas por 9 pruebas unitarias en `tests/test_gestion_datos.py`, y se diseñaron los endpoints REST en `docs/practica-07/README.md`.

   Próximo paso:
   Implementar la API REST funcional utilizando el framework Flask para administrar los dispositivos de red mediante peticiones HTTP.

### Práctica 9-10
   Desarrollo de una API REST con Flask para la gestión de dispositivos de red.
   Estado: Completada.

   Se implementó el servidor REST en `src/api/app.py` con Flask exponiendo las operaciones CRUD (`GET`, `POST`, `PUT`, `DELETE`) sobre `/api/dispositivos` con persistencia en `data/dispositivos.json` y documentación en `docs/practica-08/README.md`.

   Próximo paso:
   Consumir y validar los endpoints de la API REST desde Postman y clientes automatizados.   