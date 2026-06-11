# Asignación de Sistemas Distribuidos - RPC
# Estudiante: Yahiris Encarnación Encarnación
# Matrícula: 24-1045

import xmlrpc.client

def iniciar_cliente():
    host = '127.0.0.1'
    puerto = 8000
    url_servidor = f'http://{host}:{puerto}'
    
    try:
        # Crear un proxy para conectarse al servidor remoto
        servidor_proxy = xmlrpc.client.ServerProxy(url_servidor)
        print(f"[*] Conectado al servidor RPC en {url_servidor}")
        
        while True:
            entrada = input("\nIngresa un número entero para calcular su cuadrado (o 'q' para salir): ")
            
            if entrada.lower() == 'q':
                print("Saliendo del cliente...")
                break
                
            try:
                numero = int(entrada)
                print(f"Enviando solicitud al servidor para el número: {numero}...")
                
                # Invocación de la llamada a procedimiento remoto (RPC)
                resultado = servidor_proxy.calcular_cuadrado(numero)
                
                print(f"[+] El cuadrado de {numero} es: {resultado}")
                
            except ValueError:
                print("[!] Error: Por favor, ingresa un número entero válido.")
            
    except ConnectionRefusedError:
        print("[!] Error de conexión: El servidor RPC no está activo. Asegúrate de iniciarlo primero.")
    except Exception as e:
        print(f"[!] Ocurrió un error inesperado: {e}")

if __name__ == "__main__":
    iniciar_cliente()