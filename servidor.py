import socket

def iniciar_servidor():
    # 1. Crear el socket (AF_INET = IPv4, SOCK_STREAM = TCP)
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    # 2. Enlazar (Bind) a una IP y Puerto
    host = '127.0.0.1' # Localhost
    puerto = 65432     # Puerto no reservado (>1023)
    servidor.bind((host, puerto))
    
    # 3. Escuchar (Listen)
    servidor.listen()
    print(f"[SERVIDOR] Escuchando en {host}:{puerto}...")
    
    # 4. Aceptar conexión (Accept) - El código se detiene aquí hasta que entra alguien
    conn, addr = servidor.accept()
    with conn:
        print(f"[SERVIDOR] Conexión establecida con: {addr}")
        while True:
            # 5. Recibir datos
            datos = conn.recv(1024) # Buffer de 1024 bytes
            if not datos:
                break
            mensaje = datos.decode('utf-8')
            print(f"[CLIENTE DICE]: {mensaje}")
            
            # 6. Responder al cliente
            respuesta = input("Tú (Servidor) responde: ")
            conn.sendall(respuesta.encode('utf-8'))

if __name__ == "__main__":
    iniciar_servidor()