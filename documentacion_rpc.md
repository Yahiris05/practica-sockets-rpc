# Informe: Comunicación en Sistemas Distribuidos (Sockets vs. RPC)

**Estudiante:** Yahiris Encarnación Encarnación  
**Matrícula:** 24-1045  
**Asignatura:** Sistemas Distribuidos  

---

## 1. Introducción
En el desarrollo de sistemas distribuidos, la comunicación entre procesos distribuidos en diferentes máquinas es un pilar fundamental. Este informe detalla el diseño, implementación y análisis comparativo de dos paradigmas esenciales de comunicación:
1. **Sockets de Red:** Un mecanismo de comunicación de bajo nivel orientado al flujo de datos.
2. **Llamadas a Procedimientos Remotos (RPC):** Un paradigma de alto nivel que abstrae la red para simular llamadas a funciones locales.

---

## 2. Aplicación Cliente-Servidor utilizando Sockets

La aplicación se implementó utilizando el protocolo **TCP** (a través de `SOCK_STREAM`), lo que garantiza una entrega de datos confiable y ordenada.

### A. Servidor (`servidor_socket.py`)
El servidor funciona de manera pasiva y realiza el ciclo de vida estándar de un socket TCP:
* **`socket.socket(...)`:** Inicializa el socket IPv4 y TCP.
* **`bind((host, puerto))`:** Asocia el socket a la interfaz de red local `127.0.0.1` en el puerto `8001`.
* **`listen(5)`:** Coloca el socket en modo de escucha esperando conexiones entrantes.
* **`accept()`:** Bloquea el hilo de ejecución hasta recibir una solicitud de conexión. Devuelve un nuevo socket exclusivo para la comunicación con ese cliente específico.
* **`recv(1024)`:** Lee los datos transmitidos por el cliente (hasta 1024 bytes).
* **`sendall()`:** Envía la confirmación al cliente asegurando la transmisión total de la cadena codificada en UTF-8.

### B. Cliente (`cliente_socket.py`)
El cliente es un proceso activo que inicia la comunicación:
* **`connect((host, puerto))`:** Realiza el saludo de tres vías (3-way handshake) de TCP para establecer el canal activo.
* **`sendall()`:** Transmite el mensaje ingresado por el usuario codificado en bytes.
* **`recv(1024)`:** Espera la respuesta de confirmación del servidor y la presenta en pantalla.

---

## 3. Aplicación Cliente-Servidor utilizando RPC

Esta aplicación implementa un paradigma donde la red es transparente para el programador. Se utiliza el estándar **XML-RPC** mediante la biblioteca nativa de Python.

### A. Servidor (`servidor_rpc.py`)
* **`SimpleXMLRPCServer`:** Levanta un servidor HTTP ligero en `127.0.0.1:8000` que intercepta llamadas XML.
* **`register_function(calcular_cuadrado)`:** Publica la función de cálculo del cuadrado en el registro del servidor. Cuando el cliente hace una solicitud HTTP POST con la carga útil en XML, el servidor mapea el nombre de la función, la ejecuta y devuelve el resultado serializado.

### B. Cliente (`cliente_rpc.py`)
* **`ServerProxy(url)`:** Actúa como un *stub* (representante local). Cuando el código ejecuta `servidor_proxy.calcular_cuadrado(numero)`, el proxy empaqueta automáticamente el número entero, realiza la petición remota y desempaqueta el resultado de forma transparente para el cliente.
* **Manejo de Errores:** Incluye robustez contra entradas inválidas (`ValueError`) y caídas de red (`ConnectionRefusedError`).

---

## 4. Análisis de Diferencias y Casos de Uso (Sockets vs. RPC)

La siguiente tabla resume las diferencias clave encontradas durante el desarrollo:

| Criterio | Sockets (Bajo Nivel) | RPC (Alto Nivel) |
| :--- | :--- | :--- |
| **Abstracción** | Baja. El programador maneja buffers, direcciones IP, puertos y flujos de bytes. | Alta. El programador invoca funciones como si fueran locales. La red es invisible. |
| **Protocolo de Transporte** | Generalmente TCP o UDP directo sobre la capa de transporte. | Capa de aplicación (HTTP, XML/JSON, gRPC sobre HTTP/2). |
| **Rendimiento** | **Mayor rendimiento**. Al no tener sobrecarga de serialización pesada (HTTP/XML), la latencia es mínima. | **Menor rendimiento relativo**. La conversión a XML o JSON y el protocolo HTTP añaden *overhead*. |
| **Complejidad del Código** | Requiere codificar/decodificar buffers y gestionar conexiones manualmente. | Código más limpio y fácil de mantener debido a la abstracción. |
| **Acoplamiento** | Débil. Los mensajes son flujos binarios crudos; los sistemas pueden estructurarse libremente. | Fuerte. Requiere que el cliente conozca la firma de la función expuesta por el servidor. |

### Casos de Uso Recomendados
* **Sockets:** Ideales para aplicaciones en tiempo real (videojuegos multijugador, mensajería instantánea, streaming de audio/video) o donde la transferencia de archivos masivos requiere optimización a nivel de bytes.
* **RPC:** Ideal para arquitecturas de microservicios, llamadas API de control interno (donde el rendimiento de red no es el cuello de botella crítico) e integraciones empresariales rápidas.

---

## 5. Guía de Ejecución y Pruebas

Para probar las aplicaciones, abre terminales independientes para cada proceso:

### Prueba de Sockets
1. **Ejecutar el Servidor:**
   ```bash
   python servidor_socket.py
   ```
   *Salida esperada:*
   `2026-06-10 22:30:00,000 - INFO - Servidor de Sockets iniciado y escuchando en 127.0.0.1:8001...`

2. **Ejecutar el Cliente:**
   ```bash
   python cliente_socket.py
   ```
   *Interacción:*
   ```text
   [*] Conectándose al servidor de Sockets en 127.0.0.1:8001...
   [+] Conexión establecida con éxito.
   Ingresa el mensaje que deseas enviar al servidor: Hola Servidor
   Enviando mensaje: 'Hola Servidor'...
   
   [+] Respuesta del Servidor:
   Confirmación: Mensaje 'Hola Servidor' recibido con éxito por el servidor.
   ```

### Prueba de RPC
1. **Ejecutar el Servidor:**
   ```bash
   python servidor_rpc.py
   ```
   *Salida esperada:*
   `[*] Servidor RPC iniciado y escuchando en 127.0.0.1:8000...`

2. **Ejecutar el Cliente:**
   ```bash
   python cliente_rpc.py
   ```
   *Interacción:*
   ```text
   [*] Conectado al servidor RPC en http://127.0.0.1:8000
   
   Ingresa un número entero para calcular su cuadrado (o 'q' para salir): 5
   Enviando solicitud al servidor para el número: 5...
   [+] El cuadrado de 5 es: 25
   ```

---

## 6. Referencias Bibliográficas
* Pacheco, P. (2011). *An Introduction to Parallel Programming*. Morgan Kaufmann.
* Python Software Foundation. (2026). *socket — Low-level networking interface*. Python 3.12 Documentation. Recuperado de https://docs.python.org/3/library/socket.html
* Tanenbaum, A. S., & Van Steen, M. (2007). *Distributed Systems: Principles and Paradigms*. Pearson Prentice Hall.