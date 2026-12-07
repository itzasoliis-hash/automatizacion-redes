# Documentación y Recursos de Python

## Preguntas de Investigación

### 1. ¿Qué es la documentación oficial de un lenguaje de programación?
Es el manual técnico de referencia creado y mantenido por los desarrolladores y organizaciones responsables del lenguaje. Define de manera exacta y autorizada su sintaxis, reglas, tipos de datos, funciones integradas y bibliotecas estándar.

### 2. ¿Qué información puede encontrarse en ella?
* Guías de inicio rápido y tutoriales paso a paso.
* Referencia completa de la biblioteca estándar (módulos incluidos por defecto).
* Especificaciones de sintaxis, palabras reservadas y manejo de excepciones.
* Notas de versión, cambios recientes y características obsoletas (*deprecated*).
* Ejemplos de código funcionales y buenas prácticas recomendadas.

### 3. ¿Cómo puede ayudar a resolver dudas sobre variables, listas, diccionarios, ciclos y funciones?
Permite consultar la estructura exacta y los métodos disponibles para cada tipo de dato (por ejemplo, cómo agregar o buscar elementos en una lista o diccionario con `.get()` o `.append()`), verificar cómo se escriben correctamente los bucles `for` y `while`, y entender qué parámetros reciben o qué valores devuelven las funciones nativas sin tener que adivinar su comportamiento.

### 4. ¿Qué diferencia existe entre consultar documentación oficial y utilizar una respuesta publicada en un foro?
La documentación oficial explica el funcionamiento general, exacto y actualizado de una herramienta bajo estándares oficiales, mientras que una respuesta en un foro ofrece soluciones prácticas a problemas puntuales aportadas por otros usuarios, las cuales pueden estar desactualizadas, depender de un contexto específico o no seguir las mejores prácticas si no se verifican.

---

## Recursos Consultados

### Recurso 1: Documentación Oficial de Python 3 (Tutorial y Estructuras de Datos)
* **Nombre del recurso:** Documentación Oficial de Python 3 (En español)
* **URL:** https://docs.python.org/es/3/tutorial/datastructures.html
* **Tema que aborda:** Uso y manipulación de estructuras de datos en Python (listas, tuplas, conjuntos y diccionarios).
* **Tipo de información que ofrece:** Explicaciones teóricas acompañadas de ejemplos ejecutables en consola sobre métodos de listas, comprensión de listas y recorrido de diccionarios.
* **Utilidad para el proyecto integrador:** Es fundamental para estructurar y consultar los datos de los dispositivos de red (como nombres, direcciones IP y modelos de routers o switches) dentro del script `dispositivos.py`.
* **Ejemplo de una situación en la que lo consultarías:** Cuando necesite recorrer un diccionario que almacena la configuración de varios routers (`R1`, `R2`) para extraer únicamente sus interfaces activas o filtrar un equipo por su nombre sin provocar errores de clave (`KeyError`).

### Recurso 2: Referencia de la Biblioteca Estándar de Python
* **Nombre del recurso:** Python Standard Library Reference
* **URL:** https://docs.python.org/3/library/index.html
* **Tema que aborda:** Módulos y funciones integradas que vienen preinstaladas en Python (manejo de archivos, formatos JSON/CSV, expresiones regulares, sistema operativo).
* **Tipo de información que ofrece:** Documentación técnica detallada de clases, funciones, parámetros aceptados, excepciones que pueden lanzarse y ejemplos de implementación.
* **Utilidad para el proyecto integrador:** Permite leer y guardar respaldos de configuración o inventarios de red en archivos externos (como JSON o texto plano) dentro de las carpetas `data/` y `src/`.
* **Ejemplo de una situación en la que lo consultarías:** Si necesito importar el módulo `json` o `csv` para guardar el inventario de dispositivos simulados en GNS3 en un archivo estructurado o leer parámetros de conexión desde un archivo externo.