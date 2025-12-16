import socket

def iniciar_cliente():
    # 1. Crear el socket
    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    # 2. Conectarse al servidor (Connect)
    host = '127.0.0.1'
    puerto = 65432
    
    print(f"[CLIENTE] Intentando conectar a {host}:{puerto}...")
    cliente.connect((host, puerto))
    print("[CLIENTE] ¡Conectado!")
    
    try:
        while True:
            # 3. Enviar mensaje
            mensaje = input("Tú (Cliente) escribe algo: ")
            if mensaje.lower() == 'salir':
                break
            cliente.sendall(mensaje.encode('utf-8'))
            
            # 4. Recibir respuesta
            datos = cliente.recv(1024)
            print(f"[SERVIDOR DICE]: {datos.decode('utf-8')}")
            
    finally:
        cliente.close()

if __name__ == "__main__":
    iniciar_cliente()