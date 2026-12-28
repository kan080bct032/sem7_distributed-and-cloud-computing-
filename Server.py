import socket

HOST = '127.0.0.1' # localhost
PORT = 9000
# os.system("kill -9 $(lsof -t -i:5000) 2>/dev/null")

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print("Server is waiting for connection")

conn, addr = server.accept()
print(f"Connected by {addr}")


message = []
msg1 = int(conn.recv(1024).decode())

while(msg1>0):
    msg = conn.recv(1024).decode()
    message.append(msg)
    msg1= msg1-1

sum =0
for num in message:
    
    # print(num)
    # print(type(sum))
    sum = sum + int(num)
    
print("Client:", sum)

reply = str(sum)
conn.send(reply.encode())

conn.close()
server.close()