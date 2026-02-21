from socket import *

HOST = "localhost"
PORT = 12345

clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((HOST, PORT))
print("Connected to Server")

authenticated = False

while not authenticated: 
    username = input("Enter username: ")
    clientSocket.send(f"HELLO|{username}\n".encode())
    response = clientSocket.recv(1024).decode().strip()   
    print(response)
    if response.startswith("HELLO"):
        authenticated = True
        
while True:
    userInput = input("Enter message or enter EXIT to disconnect: ")
    if not userInput.strip():
        print("ERROR | EMPTY MESSAGE | Please enter message")
        continue
        
    if userInput.upper() == "EXIT":
        clientSocket.send("EXIT|\n".encode())
        print(clientSocket.recv(1024).decode().strip())
        break
        
    clientSocket.send(f"MSG|{userInput}\n".encode())
    print(clientSocket.recv(1024).decode().strip())
        
clientSocket.close()