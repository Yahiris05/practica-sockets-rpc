# Asignación de Sistemas Distribuidos - Sockets
# Estudiante: Yahiris Encarnación Encarnación
# Matrícula: 24-1045

import socket
import logging

# Configurar logs para visualizar las conexiones en la terminal
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def iniciar_servidor():
    host = '127.0.0.1'
    puerto = 8001
    
    # Crear un socket TCP (IPv4, SOCK_STREAM para TCP)
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    # Permitir la reutilización de la dirección para evitar errores de "Address already in use"
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    try:
        # Vincular el socket a la dirección y puerto especificados
        servidor.bind((host, puerto))
        # Habilitar el servidor para aceptar conexiones (cola máxima de 5 conexiones)
        servidor.listen(5)
        logging.info(f"Servidor de Sockets iniciado y escuchando en {host}:{puerto}...")
        
        while True:
            # Esperar una conexión entrante (bloqueante)
            conexion, direccion_cliente = servidor.accept()
            logging.info(f"Conexión establecida desde {direccion_cliente}")
            
            try:
                # Recibir los datos del cliente (máximo 1024 bytes)
                datos = conexion.recv(1024)
                if datos:
                    mensaje_cliente = datos.decode('utf-8')
                    logging.info(f"Mensaje recibido del cliente: '{mensaje_cliente}'")
                    
                    # Generar y enviar mensaje de confirmación
                    respuesta = f"Confirmación: Mensaje '{mensaje_cliente}' recibido con éxito por el servidor."
                    conexion.sendall(respuesta.encode('utf-8'))
                    logging.info("Respuesta de confirmación enviada al cliente.")
            except Exception as e:
                logging.error(f"Error al procesar la comunicación con {direccion_cliente}: {e}")
            finally:
                # Asegurar el cierre de la conexión con el cliente
                conexion.close()
                logging.info(f"Conexión con {direccion_cliente} cerrada.")
                
    except Exception as e:
        logging.error(f"Error crítico en el servidor de sockets: {e}")
    finally:
        # Asegurar el cierre del socket del servidor al finalizar
        servidor.close()

if __name__ == "__main__":
    try:
        iniciar_servidor()
    except KeyboardInterrupt:
        print("\n[*] Servidor de Sockets apagado por el usuario.")
