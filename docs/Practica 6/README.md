# Práctica 6: Más scripts en Python para la automatización de redes

## 1. Objetivo de la práctica
Ampliar la automatización de dispositivos de red mediante Python y el protocolo Telnet diseñando tres topologías distintas en GNS3 (comunicación entre routers, red LAN e interconexión de dos segmentos LAN) y desarrollando un script independiente para cada escenario que configure interfaces y consulte el estado operativo del router.

## 2. Descripción de las tres topologías

### Topología 1: Comunicación entre dos routers
* **Dispositivos:** Dos routers Cisco IOSv (`R1` y `R2`) enlazados mediante `Gi0/1` ↔ `Gi0/0`, conectados al *Network Automation Container* (NAC) a través de `Switch1` y `NAT1` (`192.168.42.0/24`).
* **Direccionamiento:** Enlace punto a punto `10.10.1.0/30` (`R1: 10.10.1.1`, `R2: 10.10.1.2`).

### Topología 2: Red LAN
* **Dispositivos:** Router `R1` (`Gi0/1`), switch multicapa Cisco IOSvL2 `S1` (`Gi0/0` y `Gi0/1`) y computadora virtual `PC1` (VPCS).
* **Direccionamiento:** Subred LAN `192.168.10.0/24` (`R1: 192.168.10.1`, `PC1: 192.168.10.10`).

### Topología 3: Interconexión de dos redes
* **Dispositivos:** Router principal `R1` interconectando dos segmentos LAN independientes mediante dos switches Ethernet y dos equipos finales (`PC1` y `PC2`).
* **Direccionamiento:**
  * Segmento LAN 1 (`Gi0/1`): `172.16.1.0/24` (`R1: 172.16.1.1`, `PC1: 172.16.1.10`).
  * Segmento LAN 2 (`Gi0/2`): `172.16.2.0/24` (`R1: 172.16.2.1`, `PC2: 172.16.2.10`).

## 3. Explicación de la función de cada script

| Script | Topología | Operaciones automatizadas |
| :--- | :--- | :--- |
| `src/practica_06/topologia_1_routers.py` | Comunicación entre dos routers | Conecta vía Telnet a `R1`, cambia su `hostname` a `R1-CORE`, asigna la IP `10.10.1.1/30` a `Gi0/1`, habilita la interfaz y despliega `show ip interface brief`. |
| `src/practica_06/topologia_2_lan.py` | Red LAN | Conecta a `R1`, configura el gateway `192.168.10.1/24` en `Gi0/1`, consulta la configuración activa de la interfaz (`show running-config interface gi0/1`) y valida conectividad con `PC1`. |
| `src/practica_06/topologia_3_dos_redes.py` | Interconexión de dos redes | Conecta a `R1`, configura simultáneamente las subredes `172.16.1.1/24` (`Gi0/1`) y `172.16.2.1/24` (`Gi0/2`), verifica interfaces y muestra la tabla de rutas (`show ip route connected`). |

## 4. Procedimiento de ejecución
1. Iniciar la topología correspondiente en GNS3 y verificar que `R1` tenga conectividad IP (`192.168.42.70`) y servicio Telnet activo.
2. Abrir la terminal en el entorno de ejecución (NAC / VS Code) y correr el script correspondiente:
   ```bash
   python3 src/practica_06/topologia_1_routers.py

## 5. Conclusiones
En esta práctica se automatizaron tareas específicas para tres escenarios de red distintos en GNS3 mediante scripts independientes en Python: en la Topología 1 se configuró un enlace punto a punto entre routers (R1-CORE), en la Topología 2 se habilitó la puerta de enlace de una red LAN y en la Topología 3 se interconectaron dos segmentos LAN distintos verificando su tabla de enrutamiento. Al trabajar con estos tres escenarios comprobamos que, aunque la estructura base de conexión Telnet se mantiene igual, los comandos y validaciones cambian según el rol del dispositivo (por ejemplo, verificar estados de interfaz frente a tablas de rutas conectadas). Las principales dificultades técnicas estuvieron relacionadas con la disponibilidad de telnetlib en versiones recientes de Python y la correcta configuración de gateways en los hosts VPCS antes de probar el enrutamiento. Verificamos el éxito de cada operación tanto mediante la salida impresa por tn.read_all() en consola como inspeccionando directamente las interfaces y pruebas ping en los dispositivos de GNS3. Automatizar estas tareas con Python representa una gran ventaja en rapidez, estandarización y reducción de errores humanos frente a la configuración manual línea por línea, y como mejora futura se puede migrar a conexiones cifradas con SSH (Netmiko) y leer los parámetros de red desde archivos JSON o CSV externos.   