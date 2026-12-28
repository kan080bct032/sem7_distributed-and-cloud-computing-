import socket

HOST = '127.0.0.1'
PORT = 9000
# os.system("kill -9 $(lsof -t -i:5000) 2>/del/null")
client = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
client.connect((HOST, PORT))

total = input("Enter total: ")
client.send(total.encode())

total = int(total)

while(total>0):
    num1 = input("Enter Number:")
    client.send(num1.encode())
    total = total - 1


reply = client.recv(1024).decode()

print("Server:", reply)