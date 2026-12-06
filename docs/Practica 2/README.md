# Práctica 2: Construcción de la red simulada en GNS3

**Asignatura:** Automatización de Infraestructura Digital I
**Equipo:** (escribir nombres de los integrantes)
**Grupo:** (indicar)

## 1. Propósito
Construir y poner en funcionamiento una infraestructura de red virtual en GNS3 que sirva como laboratorio de pruebas del proyecto integrador "Sistema de automatización y gestión de infraestructura de red". Se construyeron dos topologías:

1. **Topología 1:** red básica PC - Switch - PC.
2. **Topología 2:** dos routers Cisco IOSv y un switch multicapa Cisco IOSvL2, con direccionamiento IP y OSPF.

## 2. Estructura de la documentación
```
docs/practica-02/
├── README.md
├── topologia-01/
│   ├── topologia.png
│   ├── configuracion.md
│   └── evidencias/
└── topologia-02/
    ├── topologia.png
    ├── configuracion.md
    └── evidencias/
```

## 3. Topología 1: PC - Switch - PC
| Dispositivo | Tipo | Dirección IP | Máscara |
|---|---|---|---|
| PC1 | VPCS | 10.1.1.1 | 255.255.255.0 |
| PC2 | VPCS | 10.1.1.2 | 255.255.255.0 |
| Switch | Ethernet switch | N/A | N/A |

Conexiones: PC1 Ethernet0 - Switch Ethernet0, PC2 Ethernet0 - Switch Ethernet1.
Detalle de comandos: [topologia-01/configuracion.md](topologia-01/configuracion.md)

## 4. Topología 2: Routers y switch multicapa
| Dispositivo | Tipo / Imagen | Interfaz | Dirección IP | Loopback0 |
|---|---|---|---|---|
| R1 | Router Cisco IOSv | Gi0/0 | 10.1.1.1/24 | 1.1.1.1/32 |
| R2 | Router Cisco IOSv | Gi0/0 | 10.1.1.2/24 | 2.2.2.2/32 |
| S1 | Switch multicapa Cisco IOSvL2 | Vlan 1 | 10.1.1.3/24 | N/A |

Conexiones: R1 Gi0/0 - S1 Gi0/0, R2 Gi0/0 - S1 Gi0/1.
Protocolo de enrutamiento: OSPF proceso 1, área 0 (en R1 y R2).
Detalle de comandos: [topologia-02/configuracion.md](topologia-02/configuracion.md)

## 5. Pruebas finales
| Prueba | Resultado | Evidencia |
|---|---|---|
| R1 → R2 | (ej. Exitoso, 5/5 paquetes, 0% pérdida) | topologia-02/evidencias/05-ping-r1-r2.png |
| R2 → R1 | (completar) | topologia-02/evidencias/06-ping-r2-r1.png |
| Estado de interfaces | (completar: Gi0/0 y Loopback0 up/up) | topologia-02/evidencias/02-configuracion-r1.png |
| Vecino OSPF | (completar: estado FULL) | topologia-02/evidencias/07-ospf-neighbor.png |
| Tabla de enrutamiento | (completar) | topologia-02/evidencias/08-routing-table.png |

## 6. Preguntas de análisis

**¿Qué demuestra que el ping sea exitoso entre PC1 y PC2?**
Demuestra que existe conectividad de capa 3 entre ambas PCs: las IP están bien configuradas en la misma subred (10.1.1.0/24), los enlaces y el switch funcionan y los paquetes viajan en ambos sentidos sin bloqueo.

**¿Qué información proporciona `show ip ospf neighbor` y qué indica que la relación se estableció correctamente?**
Muestra los routers vecinos descubiertos por OSPF: Neighbor ID, prioridad, estado, tiempo restante (Dead Time), dirección del vecino e interfaz por la que se aprendió. La relación es correcta cuando el estado aparece como **FULL**, lo que indica que ambos routers sincronizaron su base de datos de estado de enlace.

**¿Qué información proporciona la tabla de enrutamiento (`show ip route`)?**
Indica a qué redes sabe llegar el router, por qué interfaz o siguiente salto, y cómo aprendió cada ruta: redes conectadas (C), direcciones locales (L) y rutas aprendidas por OSPF (O). En R1 se espera ver la red 10.1.1.0/24 y 1.1.1.1/32 como conectadas, y 2.2.2.2/32 como ruta OSPF vía 10.1.1.2.

## 7. Integración con el proyecto

**a) ¿Qué elementos de la red podrían automatizarse con Python?**
Nombres de host, direccionamiento IP de interfaces, activación de interfaces, configuración de OSPF, respaldo de configuraciones y verificación de conectividad.

**b) ¿Qué información podría obtenerse mediante un script?**
Estado de interfaces, direcciones IP, vecinos OSPF, tabla de enrutamiento, versión del sistema operativo y configuración en ejecución.

**c) ¿Qué configuraciones podrían modificarse automáticamente?**
Hostname, IP de interfaces, interfaces loopback, redes anunciadas en OSPF, VLANs y apagado/encendido de interfaces.

**d) ¿Por qué es importante tener una red de laboratorio antes de automatizar dispositivos reales?**
Porque un script con errores puede dejar sin servicio una red real. En el laboratorio se prueba sin riesgo, se corrigen fallas y se valida el comportamiento antes de usarlo en producción.

**e) ¿Cómo se usará esta infraestructura para probar los programas siguientes?**
Será el escenario donde los scripts se conectarán a R1, R2 y S1 para leer su información y aplicar cambios, comprobando que funcionan antes de llevarlos a equipos reales.

## 8. Bitácora de problemas y soluciones
| Problema encontrado | Posible causa | Solución aplicada | Resultado |
|---|---|---|---|
| (escribir un problema real) | | | |
| | | | |
| | | | |

## 9. Conclusión del equipo
(Redactar: qué aprendieron sobre GNS3, diferencias entre las dos topologías, dificultades y soluciones, importancia de la conectividad y configuración, y cómo se usará la red en el proyecto de automatización.)