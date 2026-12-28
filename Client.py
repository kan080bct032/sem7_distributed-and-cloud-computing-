import socket

HOST = '127.0.0.1'
PORT = 8000
# os.system("kill -9 $(lsof -t -i:5000) 2>/del/null")
client = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
client.connect((HOST, PORT))

message = input("Enter message for server: ")

client.send(message.encode())
reply = client.recv(1024).decode()
print("Server:", reply)