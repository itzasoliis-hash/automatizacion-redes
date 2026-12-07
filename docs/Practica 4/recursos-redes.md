# Documentación y Recursos de GNS3 y Automatización de Redes

## Preguntas de Investigación

### 1. ¿Qué tipo de problema podrías resolver consultando la documentación de GNS3?
Problemas relacionados con la instalación y configuración de máquinas virtuales (GNS3 VM), importación de imágenes IOSv de Cisco, conexión de topologías con adaptadores de red locales (Cloud / Loopback), resolución de errores de conectividad entre nodos y consumo de la API REST de GNS3.

### 2. ¿Qué diferencia existe entre la documentación de una herramienta y el repositorio de una biblioteca?
La documentación de una herramienta (como GNS3) explica cómo instalar, configurar y operar un software completo desde su interfaz o CLI. En cambio, el repositorio de una biblioteca (como Netmiko en GitHub) contiene el código fuente, el historial de versiones (*commits*), reporte de fallos (*issues*) y archivos `README` orientados a desarrolladores que integrarán ese código dentro de sus propios scripts.

### 3. ¿Qué información revisarías antes de utilizar una biblioteca de automatización?
* Versión compatible de Python y dependencias requeridas.
* Fecha de última actualización y mantenimiento activo del proyecto.
* Lista de fabricantes y sistemas operativos de red soportados (Cisco IOS, Arista, Juniper, etc.).
* Ejemplos básicos de conexión, autenticación y envío de comandos.

### 4. ¿Por qué es importante comprobar qué plataformas y funciones admite una biblioteca?
Porque cada sistema operativo de red (por ejemplo, Cisco IOSv frente a Cisco NX-OS o MikroTik) utiliza sintaxis de comandos y prompts diferentes. Si la biblioteca no soporta la plataforma específica de la topología, fallará al intentar detectar el prompt del dispositivo o al ejecutar comandos de configuración.

### 5. ¿Cómo podrían utilizarse estos recursos en las siguientes prácticas?
Servirán como guía de consulta directa al momento de conectar los scripts de Python desarrollados en `src/` con los routers virtuales en GNS3, permitiendo automatizar el envío de comandos `show`, extraer información de interfaces y aplicar configuraciones de forma masiva sin hacerlo manualmente dispositivo por dispositivo.

---

## Recursos Técnicos Consultados

### Recurso 1: Documentación Oficial de GNS3
* **Nombre del recurso:** GNS3 Documentation
* **URL:** https://docs.gns3.com/docs/
* **Tema que aborda:** Instalación, arquitectura cliente-servidor, configuración de dispositivos virtuales (appliances) y conectividad de redes simuladas en GNS3.
* **Tipo de información que ofrece:** Guías de usuario paso a paso, diagramas de arquitectura, solución de errores frecuentes (*troubleshooting*) y referencia de API.
* **Utilidad para el proyecto integrador:** Permite asegurar que la topología simulada tenga salida o comunicación estable con nuestra máquina anfitriona Windows para que los scripts de Python alcancen los routers.
* **Ejemplo de una situación en la que lo consultarías:** Cuando un router Cisco IOSv dentro de GNS3 no responda al `ping` desde Visual Studio Code y necesite verificar la configuración correcta del nodo *Cloud* o la interfaz virtual.

### Recurso 2: Repositorio y Guía de Netmiko
* **Nombre del recurso:** Netmiko (Multi-vendor library to simplify SSH connections to network devices)
* **URL:** https://github.com/ktbyers/netmiko
* **Tema que aborda:** Automatización de conexiones SSH hacia dispositivos de red de múltiples fabricantes mediante Python.
* **Tipo de información que ofrece:** Código fuente de la biblioteca, lista de `device_type` soportados (como `cisco_ios`), guías de instalación con `pip` y ejemplos prácticos de envío de comandos.
* **Utilidad para el proyecto integrador:** Será la biblioteca principal para establecer sesiones SSH desde Python hacia los equipos de la topología y automatizar tareas de administración.
* **Ejemplo de una situación en la que lo consultarías:** Cuando necesite verificar cuál es el valor exacto del parámetro `device_type` para un router Cisco IOSv o cómo usar el método `send_command()` para obtener la tabla de enrutamiento.

### Recurso 3: Documentación Oficial de NAPALM
* **Nombre del recurso:** NAPALM (Network Automation and Programmability Abstraction Layer with Multivendor support)
* **URL:** https://napalm.readthedocs.io/en/latest/
* **Tema que aborda:** Abstracción y estandarización de operaciones de red (obtención de datos estructurados y gestión de configuraciones) en entornos multivendor.
* **Tipo de información que ofrece:** Documentación técnica de drivers soportados, matriz de funciones disponibles por fabricante (*getters*) y ejemplos de uso.
* **Utilidad para el proyecto integrador:** Facilita la obtención de información de red (como hechos del dispositivo, interfaces e IP) directamente en formato de diccionarios de Python sin tener que analizar texto plano manualmente.
* **Ejemplo de una situación en la que lo consultarías:** Si deseo comparar si el driver `ios` de NAPALM soporta la función `get_interfaces_ip()` para extraer las direcciones IP de todos los routers en formato JSON/diccionario.