# Práctica 1: Mi estación de automatización de redes

## 1. Datos del equipo
* **Alumnos:** Itzallana Johanna Solis Barron, Maria Fernanda Garcia Cano, Carlos Martin Cobos Hernandez, Andrik Alexander Pino Herebia, Hector Hugo Dominguez Pina
* **Grupo:** 3IRI3V
* **Asignatura:** Automatización de Infraestructura Digital I
* **Fecha:** 17/Septiembre/2026

## 2. Propósito de la práctica
Preparar y configurar el entorno de trabajo local y colaborativo necesario para desarrollar proyectos de automatización de redes, integrando herramientas de programación en Python, control de versiones con Git/GitHub y simulación de redes virtuales mediante GNS3 y VMware Workstation.

## 3. Herramientas instaladas
* **Entorno de programación:** Python 3, Visual Studio Code (con extensión oficial de Python) y entorno virtual (`venv`).
* **Control y herramientas de desarrollo:** Git, cuenta y repositorio en GitHub (`automatizacion-redes`), Postman, OpenConnect y Docker Desktop.
* **Laboratorio de redes virtuales:** GNS3 GUI, VMware Workstation Pro y máquina virtual GNS3 VM.

## 4. Configuración realizada
1. **Python y VS Code:** Instalación de Python 3 con soporte en línea de comandos (`PATH`), creación de la carpeta de trabajo `automatizacion-redes`, activación del entorno virtual (`venv`) y ejecución del script inicial `src/hola_mundo.py`.
2. **Git y GitHub:** Configuración de identidad global (`user.name` y `user.email`), creación del repositorio remoto `automatizacion-redes` y estructuración de directorios base (`src/`, `tests/`, `data/`, `docs/`).
3. **GNS3 y Virtualización:** Extracción e importación de la imagen `GNS3 VM.ova` en VMware Workstation Pro, ajustando recursos de CPU/RAM (con virtualización Intel VT-x habilitada) y enlazando la máquina virtual con GNS3 GUI desde `Edit > Preferences > GNS3 VM`.

## 5. Verificación del entorno
| Elemento | Estado | Verificación realizada |
| :--- | :--- | :--- |
| Python 3 + `venv` | Funcionando | Consulta de versión en terminal y ejecución correcta de `hola_mundo.py`. |
| Visual Studio Code | Configurado | Carpeta de proyecto abierta e intérprete del entorno virtual seleccionado. |
| Git y GitHub | Conectados | Identidad configurada, primer `commit` y sincronización exitosa con `git push`. |
| Postman, OpenConnect y Docker | Operativos | Aplicaciones iniciadas correctamente y prueba de contenedor básico en Docker. |
| GNS3 GUI + GNS3 VM | Integrados | Ambos servidores en estado verde dentro del panel *Servers Summary* de GNS3. |

## 6. Estructura del proyecto
```text
automatizacion-redes/
├── README.md
├── requirements.txt
├── src/
│   └── hola_mundo.py
├── tests/
├── data/
└── docs/
    └── practica-01/
        ├── README.md
        ├── instalacion.md
        ├── configuracion.md
        ├── verificacion.md
        └── evidencias/