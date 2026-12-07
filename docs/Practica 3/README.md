# Práctica 3: Primer programa de Python para representar información de dispositivos

## 1. Propósito de la práctica
Desarrollar un programa en Python (`src/dispositivos.py`) capaz de almacenar, organizar, evaluar y mostrar en consola la información técnica de los dispositivos de red de la topología simulada en GNS3 (`R1`, `R2` y `S1`), utilizando estructuras fundamentales del lenguaje antes de implementar conexiones reales mediante bibliotecas de automatización.

## 2. Conceptos utilizados
* **Variables y tipos de datos (`str`):** Almacenamiento de atributos individuales como nombre, tipo, dirección IP, interfaz y estado.
* **Función `print()`:** Despliegue formateado de la información de los equipos en la terminal.
* **Diccionarios (`dict`):** Agrupación estructurada de los pares clave-valor que describen a cada dispositivo de red.
* **Listas (`list`):** Colección ordenada que contiene los diccionarios de todos los dispositivos de la infraestructura.
* **Ciclo `for`:** Iteración automática para recorrer la lista de equipos sin repetir bloques de código.
* **Condicional `if / else`:** Evaluación lógica del estado operativo (`"Activo"` vs `"Fuera de servicio"`) para emitir alertas.
* **Funciones (`def`):** Encapsulamiento de la lógica de visualización (`mostrar_dispositivo()`) y búsqueda por nombre para reutilizar código.

## 3. Dispositivos representados

| Dispositivo | Tipo | Dirección IP | Estado | Función |
| :--- | :--- | :--- | :--- | :--- |
| **R1** | Router | 10.1.1.1 | Activo | Enrutamiento (OSPF) |
| **R2** | Router | 10.1.1.2 | Activo | Enrutamiento (OSPF) |
| **S1** | Switch | 10.1.1.3 | Activo | Conectividad (Capa 2/3) |

## 4. Tabla de pruebas y verificación

| Prueba | Resultado esperado | Resultado obtenido |
| :--- | :--- | :--- |
| **Mostrar dispositivos** | Se muestran todos los dispositivos de la lista (`R1`, `R2`, `S1`). | Exitoso: se imprimieron los 3 equipos en consola. |
| **Mostrar IP** | Aparece la dirección IP correspondiente de cada dispositivo. | Exitoso: `10.1.1.1`, `10.1.1.2` y `10.1.1.3`. |
| **Verificar estado** | Se identifica si el dispositivo está disponible o requiere atención. | Exitoso: al cambiar `S1` a `"Fuera de servicio"`, mostró alerta. |
| **Modificar IP** | Se muestra temporalmente el nuevo valor asignado en `R1`. | Exitoso: reflejó el cambio de IP en la salida. |
| **Restaurar información** | Se recupera el valor original (`10.1.1.1`) tras la prueba. | Exitoso: información restaurada correctamente. |

## 5. Preguntas de análisis

1. **¿Por qué es útil representar la información de los dispositivos mediante un programa?**
   Porque permite centralizar, consultar y procesar el inventario de red de manera rápida, estructurada y escalable, evitando revisar manualmente cada equipo.
2. **¿Qué ventaja ofrece utilizar un diccionario para representar un dispositivo?**
   Permite asociar cada dato con una clave descriptiva (`"nombre"`, `"ip"`, `"estado"`), haciendo que el acceso a la información sea claro y legible sin depender de posiciones numéricas.
3. **¿Qué ventaja ofrece utilizar una lista para representar varios dispositivos?**
   Facilita almacenar múltiples diccionarios de equipos dentro de una sola estructura que puede recorrerse, filtrarse o ampliarse dinámicamente.
4. **¿Qué tarea permite realizar el ciclo `for`?**
   Permite automatizar el recorrido elemento por elemento sobre toda la lista de dispositivos para aplicarles las mismas operaciones o validaciones.
5. **¿Para qué se utilizó la estructura `if`?**
   Para tomar decisiones lógicas evaluando el valor de la clave `"estado"` y determinar automáticamente si un equipo está operativo o requiere atención.
6. **¿Qué ventaja tiene utilizar una función?**
   Evita la duplicación de código, mejora la organización del script y permite reutilizar tareas específicas (como imprimir los datos o buscar un dispositivo) llamándolas por su nombre.
7. **¿Qué información de los dispositivos podría obtener automáticamente un programa en una etapa posterior?**
   El estado real de las interfaces, uso de CPU/memoria, tablas ARP, vecinos OSPF, tablas de enrutamiento y respaldos de configuración.
8. **¿Qué diferencia existe entre representar información de un dispositivo y obtener esa información directamente desde el dispositivo?**
   Representar información utiliza datos estáticos definidos localmente en el código, mientras que obtenerla directamente implica conectarse por red (SSH/API) al equipo real o simulado para consultar su estado vivo en tiempo real.
9. **¿Cómo podría evolucionar este programa para convertirse en una herramienta de automatización de redes?**
   Integrando bibliotecas como Netmiko o NAPALM para reemplazar los datos fijos por conexiones SSH hacia los routers de GNS3, permitiendo extraer información real y enviar comandos de configuración masiva.
10. **¿Qué relación existe entre esta práctica, la Práctica 2 y las siguientes prácticas del proyecto integrador?**
    La Práctica 2 aportó la topología simulada (`R1`, `R2`, `S1`), esta Práctica 3 creó la estructura de datos en Python para modelar esos mismos equipos, y las siguientes prácticas conectarán ambos mundos para automatizar la red.

## 6. Problemas y soluciones

| Problema | Causa | Solución |
| :--- | :--- | :--- |
| Error `KeyError` al imprimir atributos ampliados en algunos dispositivos. | No todos los diccionarios de la lista tenían las nuevas claves (`fabricante`, `protocolo`). | Se homogeneizaron las claves en todos los diccionarios y se usó el método `.get()` como respaldo. |
| La búsqueda por nombre no encontraba el equipo si se escribía en minúsculas (`r1`). | Comparación estricta sensible a mayúsculas y minúsculas. | Se aplicó `.strip().lower()` tanto al texto ingresado por el usuario como al nombre almacenado. |

## 7. Conclusión
En esta práctica aprendí a utilizar estructuras fundamentales de Python —como variables, diccionarios, listas, ciclos `for`, condicionales `if` y funciones— para modelar de manera organizada los dispositivos de red (`R1`, `R2` y `S1`) configurados previamente en GNS3. Al integrar validaciones de estado y una función de búsqueda por nombre, comprobé cómo la programación permite gestionar inventarios de infraestructura sin repetir código y minimizando errores humanos. Este script `dispositivos.py` sienta las bases lógicas del proyecto integrador, ya que en las siguientes etapas evolucionará para conectarse directamente a los nodos virtuales de GNS3 mediante bibliotecas de automatización y extraer o modificar sus configuraciones en tiempo real.