# Práctica de Sistemas Distribuidos: Sockets y RPC

Este repositorio contiene la implementación práctica para la asignatura de **Sistemas Distribuidos**, enfocada en demostrar la comunicación entre procesos utilizando dos paradigmas distintos: Sockets TCP y Llamadas a Procedimientos Remotos (RPC).

## Estudiante
* **Nombre:** Yahiris Encarnación Encarnación
* **Matrícula:** 24-1045

---

## Estructura del Proyecto

El proyecto está organizado de la siguiente manera:

* **Aplicación de Sockets (TCP):**
  * [`servidor_socket.py`](./servidor_socket.py): Servidor TCP que escucha peticiones y responde con confirmaciones.
  * [`cliente_socket.py`](./cliente_socket.py): Cliente interactivo que envía mensajes de texto al servidor.
* **Aplicación de RPC (XML-RPC):**
  * [`servidor_rpc.py`](./servidor_rpc.py): Servidor RPC que expone la función para calcular el cuadrado de un número.
  * [`cliente_rpc.py`](./cliente_rpc.py): Cliente interactivo que solicita números y llama a la función remota.
* **Documentación e Informe:**
  * [`documentacion_rpc.md`](./documentacion_rpc.md): Informe explicativo con análisis comparativo, ventajas/desventajas de cada paradigma y referencias bibliográficas en formato APA.

---

## Requisitos
* Python 3.x instalado.

## Guía de Ejecución

### 1. Comunicación por Sockets
En terminales separadas, ejecuta:
```bash
# Terminal 1: Iniciar el Servidor
python servidor_socket.py

# Terminal 2: Iniciar el Cliente
python cliente_socket.py
```

### 2. Comunicación por RPC
En terminales separadas, ejecuta:
```bash
# Terminal 1: Iniciar el Servidor
python servidor_rpc.py

# Terminal 2: Iniciar el Cliente
python cliente_rpc.py
```
