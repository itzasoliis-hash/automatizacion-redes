# Práctica 2: Construcción de la red simulada en GNS3

## 1. Propósito de la práctica
Construir, configurar y verificar una infraestructura de red virtual funcional en GNS3 mediante dos topologías progresivas (una red básica con PCs y un switch, y una red enrutada con routers Cisco IOSv, switch multicapa IOSvL2 y protocolo OSPF), documentando las configuraciones y pruebas de conectividad en el repositorio de GitHub como laboratorio base para el proyecto integrador.

## 2. Relación con el proyecto integrador
La topología construida con los routers `R1`, `R2` y el switch `S1` servirá como el entorno de pruebas controlado donde los scripts de Python interactuarán posteriormente para consultar interfaces, tablas de enrutamiento y automatizar configuraciones sin poner en riesgo equipos físicos de producción.

## 3. Topologías construidas

### Topología 1: Primera red en GNS3 (`MiPrimeraTopologia`)
* **Dispositivos:** 1 Ethernet Switch (`Switch1`) y 2 computadoras virtuales (`PC1` y `PC2`).
* **Direccionamiento:**
  * `PC1`: `10.1.1.1 /24`
  * `PC2`: `10.1.1.2 /24`
* **Análisis de conectividad:** El `ping` exitoso entre `PC1` y `PC2` demuestra que el enlace físico virtual (capa 1) y la conmutación de tramas a través del switch (capa 2), así como el direccionamiento IPv4 dentro de la misma subred (capa 3), operan correctamente.

### Topología 2: Red de routers y switch multicapa (`MiSegundaTopologia`)
* **Dispositivos:** 2 routers Cisco IOSv (`R1` y `R2`) y 1 switch multicapa Cisco IOSvL2 (`S1`).
* **Direccionamiento y protocolos:**
  * **R1:** `Gi0/0` (`10.1.1.1/24`), `Loopback 0` (`1.1.1.1/32`), OSPF área 0 habilitado.
  * **R2:** `Gi0/0` (`10.1.1.2/24`), `Loopback 0` (`2.2.2.2/32`), OSPF área 0 habilitado.
  * **S1:** `VLAN 1` (`10.1.1.3/24`) para administración.
* **Análisis de OSPF y enrutamiento:**
  * El comando `show ip ospf neighbor` muestra el *Neighbor ID* (`2.2.2.2` desde R1), la prioridad, el estado `FULL/DR` o `FULL/BDR` (indicando adyacencia completa) y la interfaz local (`GigabitEthernet0/0`).
  * El comando `show ip route` muestra las redes directamente conectadas (`C` y `L`, como `10.1.1.0/24` y `1.1.1.1/32`) y las rutas aprendidas dinámicamente mediante OSPF (`O`, como `2.2.2.2/32` vía `10.1.1.2`).

## 4. Pruebas finales de conectividad y operación

| Prueba | Resultado | Evidencia |
| :--- | :--- | :--- |
| **R1 → R2** | Exitosa (`Success rate is 100 percent (5/5)`) | `topologia-02/evidencias/05-ping-r1-r2.png` |
| **R2 → R1** | Exitosa (`Success rate is 100 percent (5/5)`) | `topologia-02/evidencias/06-ping-r2-r1.png` |
| **Estado de interfaces** | Interfaces `Gi0/0` y `Loopback0` en estado `up/up` | `topologia-02/evidencias/02-configuracion-r1.png` |
| **Vecino OSPF** | Adyacencia establecida en estado `FULL` entre R1 y R2 | `topologia-02/evidencias/07-ospf-neighbor.png` |
| **Tabla de enrutamiento** | Rutas conectadas (`C`) y ruta OSPF (`O 2.2.2.2/32`) visibles | `topologia-02/evidencias/08-routing-table.png` |

## 5. Bitácora de problemas y soluciones

| Problema encontrado | Posible causa | Solución aplicada | Resultado |
| :--- | :--- | :--- | :--- |
| Al reiniciar la topología en GNS3 se perdió la IP configurada en `PC1` y `PC2`. | VPCS no guarda automáticamente los cambios en memoria no volátil. | Se ejecutó el comando `save` en la consola de cada VPCS después de asignar la IP. | La configuración de red persistió al detener e iniciar nuevamente los nodos. |
| Demora en el arranque inicial de la consola de `R1`, `R2` y `S1`. | Tiempo normal de descompresión y *booteo* de las imágenes Cisco IOSv en GNS3 VM. | Se esperó a que finalizara la carga del sistema operativo antes de ingresar al modo privilegiado (`enable`). | Acceso completo a la CLI de los tres dispositivos Cisco. |

## 6. Integración con el proyecto
* **a) Elementos automatizables con Python:** Los routers `R1`, `R2` y el switch `S1` mediante conexiones SSH o consola.
* **b) Información obtenible mediante script:** Estado de interfaces (`show ip interface brief`), vecinos OSPF (`show ip ospf neighbor`), tablas de enrutamiento (`show ip route`) y versiones de IOS.
* **c) Configuraciones modificables automáticamente:** Asignación de direcciones IP, creación de VLANs, rutas estáticas/OSPF, descripciones de interfaces y respaldos de `running-config`.
* **d) Importancia del laboratorio virtual:** Permite probar scripts y validar cambios de red de manera segura y aislada sin provocar interrupciones en equipos físicos reales.
* **e) Uso en siguientes prácticas:** Funcionará como la red destino a la que se conectarán nuestros programas en Python utilizando bibliotecas como Netmiko y NAPALM.

## 7. Conclusiones
En esta práctica se consolidó el manejo del entorno de simulación GNS3 construyendo desde una red LAN básica con VPCS hasta una topología enrutada con equipos Cisco IOSv, switch multicapa IOSvL2 y enrutamiento dinámico OSPF. Se comprendió la diferencia entre el direccionamiento estático en hosts finales y el intercambio dinámico de rutas entre routers, así como la importancia de guardar las configuraciones (`save` en VPCS y `write` en Cisco IOS). Esta infraestructura virtualizada constituye la base fundamental sobre la cual se ejecutarán y validarán los programas de automatización en Python durante las siguientes etapas del proyecto integrador.