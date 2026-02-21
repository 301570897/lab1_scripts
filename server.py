from socket import *

HOST = "localhost"
PORT = 12345
Length = 256

#create TCP socket
serverSocket = socket(AF_INET, SOCK_STREAM)

#bind socket
serverSocket.bind((HOST, PORT))
serverSocket.listen()

print("Server listening")

#accept TCP connection
clientSocket, addr = serverSocket.accept()
print("connected", addr)
    
authenticated = False
username = ""

while True:
    try:
        message = clientSocket.recv(1024).decode().rstrip("\n")
        
        if not message:
            print("Client disconnected")
            break
        
        print("message received:", message)
        
        #check if message exceed length
        if len(message) > Length:
            clientSocket.send("ERROR: Message too long\n".encode())
            continue
        
        #command format
        if message.count("|") != 1:
                clientSocket.send("ERROR Invalid format\n".encode())
                continue
        command, data = message.split("|", 1)
            
        if not authenticated:
            if command != "HELLO":
                clientSocket.send(b"ERROR | HELLO required | Introduce first\n")
                continue
            
            if data == "":
                clientSocket.send("ERROR | Username required\n".encode())
                continue
            
            username = data
            authenticated = True
            clientSocket.send(f"HELLO | Welcome {username}\n".encode())
            continue
        
        if "|" not in message or message.count("|") != 1:
            clientSocket.send("ERROR Invalid format\n".encode())
            continue
        
        command, data = message.split("|", 1)
        
        if command == "MSG":
            if data == "":                              #empty message handling
                clientSocket.send("ERROR | Blank message | Please enter a message:) \n".encode())
                continue
            else:
                print(f"{username}: {data}")  
                clientSocket.send("OK | Message received\n".encode())
                
        elif command == "EXIT":
            clientSocket.send("OK | Goodbye\n".encode())
            break
        else:
            clientSocket.send("Error | Unknown command\n".encode())
        
    except Exception as e:
        print("Server error:", e)
        break
    
clientSocket.close()
serverSocket.close()
print("Server closed")