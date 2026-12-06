# Práctica 3: Primer programa de Python para representar información de dispositivos

## 1. Propósito
En esta práctica se desarrolló un programa en Python (`src/dispositivos.py`) que representa y muestra la información de los dispositivos de la red simulada en GNS3 construida en la Práctica 2 (Topología 2: dos routers Cisco IOSv y un switch multicapa Cisco IOSvL2). La información se define dentro del programa; todavía no hay conexión real con GNS3.

## 2. Conceptos utilizados
- **Variables:** almacenan datos con un nombre.
- **Tipos de datos:** cadenas de texto (`str`) para nombres, IPs y estados.
- **print():** muestra información en pantalla.
- **Diccionarios:** agrupan los datos de un dispositivo en pares clave-valor.
- **Listas:** contienen varios dispositivos en una sola estructura.
- **Ciclo for:** recorre la lista de dispositivos.
- **Condicional if:** decide si un dispositivo está disponible o requiere atención.
- **Funciones:** `mostrar_dispositivo()` y `buscar_dispositivo()` reutilizan código.

## 3. Dispositivos representados
| Dispositivo | Tipo | Dirección IP | Estado | Función |
|---|---|---|---|---|
| R1 | Router (Cisco IOSv) | 10.1.1.1 (Loopback 1.1.1.1) | Activo | Enrutamiento |
| R2 | Router (Cisco IOSv) | 10.1.1.2 (Loopback 2.2.2.2) | Activo | Enrutamiento |
| S1 | Switch multicapa (Cisco IOSvL2) | 10.1.1.3 (Vlan 1) | Activo | Conectividad |

## 4. Evidencias
Las capturas están en la carpeta `evidencias/`.

- Evidencia 1: estructura del repositorio
- Evidencia 2: código desarrollado
- Evidencia 3: ejecución del programa
- Evidencia 4: representación de R1 y R2
- Evidencia 5: código con la lista de dispositivos
- Evidencia 6: ejecución mostrando todos los dispositivos
- Evidencia 7: repositorio actualizado en GitHub

## 5. Pruebas
| Prueba | Resultado esperado | Resultado obtenido |
|---|---|---|
| Mostrar dispositivos | Se muestran todos | (completar con lo que observaste) |
| Mostrar IP | Aparece la IP de cada dispositivo | (completar) |
| Verificar estado | Se identifica el estado | (completar) |
| Modificar IP | Se muestra el nuevo valor | (completar) |
| Restaurar información | Se recupera el valor correcto | (completar) |

## 6. Problemas y soluciones
| Problema | Causa | Solución |
|---|---|---|
| (escribe un problema real) | | |

## 7. Conclusión
(Escribe aquí la conclusión del equipo.)