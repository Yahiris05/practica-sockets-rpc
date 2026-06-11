# Asignación de Sistemas Distribuidos - RPC
# Estudiante: Yahiris Encarnación Encarnación
# Matrícula: 24-1045

from xmlrpc.server import SimpleXMLRPCServer
import logging

# Configurar logs para ver la actividad del servidor en la terminal
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

def calcular_cuadrado(numero):
    """Función remota que calcula y devuelve el cuadrado de un número."""
    try:
        resultado = numero * numero
        logging.info(f"Solicitud procesada: cuadrado de {numero} es {resultado}")
        return resultado
    except Exception as e:
        logging.error(f"Error al procesar la solicitud: {e}")
        return None

def iniciar_servidor():
    host = '127.0.0.1'
    puerto = 8000
    
    try:
        # Instanciar el servidor RPC
        servidor = SimpleXMLRPCServer((host, puerto), allow_none=True)
        print(f"[*] Servidor RPC iniciado y escuchando en {host}:{puerto}...")
        
        # Registrar la función para que los clientes puedan invocarla
        servidor.register_function(calcular_cuadrado, "calcular_cuadrado")
        
        # Mantener el servidor en ejecución
        servidor.serve_forever()
    except Exception as e:
        print(f"[!] Error crítico al iniciar el servidor: {e}")

if __name__ == "__main__":
    try:
        iniciar_servidor()
    except KeyboardInterrupt:
        print("\n[*] Servidor apagado por el usuario.")