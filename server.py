import socket 

HOST = "127.0.0.1"
PORT = 65432

# Criando um Socket TCP
# AF_INET → Define o tipo de endereçamento, no caso IPv4 
# SOCK_STREAM → Define que a conexão será no protocolo TCP

# Aqui será criado o socket que vai ser usado como canal de comunicação

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM) 

# O método .bind associa o socket a um endereço IP+HOST. O HOST 127.0.0.1 só aceita conexões
#da própra máquina, enquanto o 0.0.0.0 aceita conexões de qualquer IP (rede local ou internet)

server_socket.bind((HOST, PORT)) 

# Colocando o servidor em modo de escuta
# (aguarda conexão de clientes)

server_socket.listen() #aqui poderia definir um limite de conexão ex.: listen(5
print(f"servidor ouvindo em {HOST}:{PORT}...")

#Loop para aceitar vários clientes

while True:

    # Aceita uma conexão de cliente
    conn, addr = server_socket.accept()
    print(f"conectado por {addr}") # Mostra quem conectou (IP, porta)

    # Loop para comunicação com o cliente
    while True:
        #Recebe até 1024 bytes de dados do cliente
        data = conn.recv(1024)
        if not data:
            # Se não receber nada, significa que o cliente desconectou
            break
        # Envia de volta os mesmos dados recebidos (ECHO)
        conn.sendall(data)

    # Fecha a conexão com o cliente
    conn.close()
    print(f"Conexão encerrada com {addr}")