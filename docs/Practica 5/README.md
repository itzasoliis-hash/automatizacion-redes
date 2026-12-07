# Práctica 5: Mi primer script en Python para la automatización de redes

## 1. Objetivo de la práctica
Construir una topología de laboratorio en GNS3 integrando el *Network Automation Container* (NAC) y un router Cisco IOSv (`R1`), para desarrollar y ejecutar un script en Python (`src/automatizacion_telnet.py`) mediante la biblioteca `telnetlib` que automatice la creación de interfaces Loopback y la configuración del protocolo de enrutamiento OSPF.

## 2. Relación con las prácticas anteriores
En las prácticas 1 a 4 se preparó el entorno de trabajo, se diseñaron topologías en GNS3, se modelaron dispositivos en Python con estructuras de datos y se evaluaron fuentes técnicas. Esta Práctica 5 conecta por primera vez un programa real en Python con un dispositivo de red virtualizado para aplicar configuraciones de forma automatizada.

## 3. Topología y direccionamiento utilizados
La topología `MiPrimerScript` está compuesta por el contenedor Docker **Network Automation Container (NAC)**, un **Ethernet Switch**, una **NAT Cloud**, un switch multicapa **S1 (Cisco IOSvL2)** y un router **R1 (Cisco IOSv)**.

| Dispositivo | Interfaz | Dirección IP | Máscara | Función |
| :--- | :--- | :--- | :--- | :--- |
| **NAT1** | `nat0` | `192.168.122.1` | `255.255.255.0` | Servidor DHCP y salida a Internet para el NAC. |
| **NAC** | `eth0` | `192.168.122.15` (DHCP) | `255.255.255.0` | Estación de ejecución del script en Python 3. |
| **R1** | `Gi0/0` | `192.168.122.70` | `255.255.255.0` | Interfaz de administración accesible vía Telnet. |
| **R1** | `Loopback 0` | `1.1.1.1` | `255.255.255.255` | Interfaz virtual configurada mediante script. |
| **R1** | `Loopback 1` | `2.2.2.2` | `255.255.255.255` | Segunda interfaz virtual configurada mediante script. |

## 4. Entorno y explicación del script (`src/automatizacion_telnet.py`)
* **Versión de Python utilizada:** Python 3.x dentro del *Network Automation Container* (compatible con `telnetlib`).
* **Funcionamiento del código:**
  1. Importa los módulos `getpass` (para ocultar la contraseña al escribirla en consola) y `telnetlib` (para abrir el socket TCP al puerto 23 de `R1`).
  2. Solicita credenciales de acceso y espera los prompts exactos del router (`b"Username: "` y `b"Password: "`) mediante `tn.read_until()`.
  3. Envía los comandos codificados en ASCII con `tn.write()`, ingresando a modo privilegiado (`enable`) y configuración global (`configure terminal`).
  4. Crea las interfaces `Loopback 0` (`1.1.1.1/32`) y `Loopback 1` (`2.2.2.2/32`), habilita `router ospf 1` anunciando `0.0.0.0 0.0.0.0 area 0`, guarda la configuración con `write memory` y cierra la sesión desplegando toda la salida de consola con `tn.read_all()`.

## 5. Tabla de pruebas y verificación

| Prueba | Resultado esperado | Resultado obtenido | Evidencia |
| :--- | :--- | :--- | :--- |
| **Asignación IP en NAC** | Obtención de IP por DHCP desde `NAT1`. | Exitoso (`192.168.122.15`). | `evidencias/02-ip-nac.png` |
| **Conectividad y Telnet manual** | Respuesta de `ping` y acceso CLI a `R1`. | Exitoso (`R1>` accesible). | `evidencias/03-telnet-manual.png` |
| **Ejecución de script Python** | Envío automático de comandos sin errores. | Exitoso (salida completa en NAC y `debug telnet` en R1). | `evidencias/04-ejecucion-script.png` |
| **Verificación de Loopbacks y OSPF** | `Loopback0`, `Loopback1` activas y proceso OSPF 1 operando. | Exitoso (`show ip interface brief` y `show ip protocols`). | `evidencias/05-verificacion-r1.png` |

## 6. Problemas y soluciones

| Problema encontrado | Causa | Solución aplicada |
| :--- | :--- | :--- |
| El NAC solo mostraba dirección IPv6 al iniciar por primera vez. | La interfaz `eth0` tenía comentada la configuración DHCP en `/etc/network/interfaces`. | Se descomentaron las líneas `auto eth0` e `iface eth0 inet dhcp` y se reinició el contenedor. |
| Conexión Telnet rechazada al intentar acceder a `R1` tras ponerle IP. | Las líneas virtuales `vty 0 4` no tenían configurada autenticación ni protocolo de entrada. | Se configuró `username`, `login local` y `transport input all` en `line vty 0 4`. |
| Advertencia de obsolescencia de `telnetlib` en Python moderno. | `telnetlib` fue marcada como *deprecated* en Python 3.11 y retirada en 3.13. | Se ejecutó directamente dentro del NAC que cuenta con una versión compatible de Python 3. |

## 7. Conclusión individual

**Itzallana Johanna Solis Barron:**
En esta práctica experimenté la transición fundamental de modelar dispositivos de red con datos estáticos en Python a interactuar directamente con un router real virtualizado en GNS3 para modificar su configuración de manera automatizada. Al integrar el *Network Automation Container* con `R1` mediante la biblioteca `telnetlib`, comprendí cómo un script puede emular una sesión de administrador, esperar los mensajes exactos de autenticación del equipo y ejecutar bloques completos de comandos como la creación de interfaces Loopback y el enrutamiento OSPF en cuestión de segundos. Asimismo, identifiqué las limitaciones de seguridad de Telnet al transmitir texto plano y la importancia de proteger las credenciales dentro del código y del repositorio en GitHub, preparando el terreno para migrar hacia protocolos cifrados como SSH con bibliotecas modernas como Netmiko en las siguientes etapas del proyecto.