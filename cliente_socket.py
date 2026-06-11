# Asignación de Sistemas Distribuidos - Sockets
# Estudiante: Yahiris Encarnación Encarnación
# Matrícula: 24-1045

import socket

def iniciar_cliente():
    host = '127.0.0.1'
    puerto = 8001
    
    print(f"[*] Conectándose al servidor de Sockets en {host}:{puerto}...")
    
    # Crear el socket TCP (IPv4, SOCK_STREAM)
    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        # Establecer la conexión con el servidor
        cliente.connect((host, puerto))
        print("[+] Conexión establecida con éxito.")
        
        # Solicitar mensaje al usuario
        mensaje = input("Ingresa el mensaje que deseas enviar al servidor: ")
        
        if not mensaje.strip():
            mensaje = "Mensaje vacío predeterminado del cliente."
            
        print(f"Enviando mensaje: '{mensaje}'...")
        # Enviar los datos codificados en utf-8
        cliente.sendall(mensaje.encode('utf-8'))
        
        # Recibir la respuesta del servidor (máximo 1024 bytes)
        respuesta = cliente.recv(1024)
        print(f"\n[+] Respuesta del Servidor:\n{respuesta.decode('utf-8')}")
        
    except ConnectionRefusedError:
        print("[!] Error de conexión: El servidor de sockets no está activo. Asegúrate de iniciarlo primero.")
    except socket.timeout:
        print("[!] Error: Se agotó el tiempo de espera para la comunicación.")
    except Exception as e:
        print(f"[!] Ocurrió un error inesperado: {e}")
    finally:
        # Asegurar el cierre del socket al terminar
        cliente.close()
        print("\n[*] Conexión cerrada.")

if __name__ == "__main__":
    iniciar_cliente()
