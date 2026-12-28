import socket

HOST = '127.0.0.1' # localhost
PORT = 8000
# os.system("kill -9 $(lsof -t -i:5000) 2>/dev/null")

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print("Server is waiting for connection")

conn, addr = server.accept()
print(f"Connected by {addr}")

message = conn.recv(1024).decode()
print("Client:", message)

reply = input("Enter message for client: ")
conn.send(reply.encode())

conn.close()
server.close()