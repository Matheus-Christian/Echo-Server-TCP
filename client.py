import socket

# Endereço e porta do servidor
HOST = "127.0.0.1" # IP dos ervidor local
PORT =  65432      # Mesma porta do servidor

# Criando o socket TCP
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Conectando ao servidor no IP/Porta definidos
client_socket.connect((HOST, PORT))

# Definindo a mensagem a ser enviada
mensagem = "Você se concectou com o servidor!"

# Enviando a mensagem (precisa converter string em bytes com encode())
client_socket.sendall(mensagem.encode())

# Recebendo a resposta do servidor (até 1024 bytes)
data = client_socket.recv(1024)

# Convertendo os bytes de volta para string e exibindo
print(f"Recebi do servidor: {data.decode()}")

# fechando a conexão
client_socket.close()