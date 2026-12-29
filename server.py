import os
import socket
import threading 

# List to keep track of connected clients
clients = []

# Broadcast message to all connected clients
def broadcast(message, _client):
    for client in clients:
        if client != _client:
            try:
                client.send(message)
            except:
                # Remove the client if sending fails
                clients.remove(client)

# Handle communication with a client
def handle_client(client, addr):
    print(f"[NEW CONNECTION] {addr} connected.")
    try:
        username = client.recv(1024).decode('utf-8')
        broadcast(f"{username} has joined the chat!".encode('utf-8'), client)
        clients.append(client)

        while True:
            message = client.recv(1024)
            if not message:
                break
            print(f"{username}: {message.decode('utf-8')}")
            broadcast(f"{username}: {message.decode('utf-8')}".encode('utf-8'), client)

    except:
        print(f"[DISCONNECT] {addr} disconnected.")
    finally:
        clients.remove(client)
        client.close()
        broadcast(f"{username} has left the chat.".encode('utf-8'), client)

# Main server function
def start_server():
    host = os.environ.get("CHAT_HOST", "127.0.0.1")
    port = int(os.environ.get("CHAT_PORT", "12345"))
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  #IPv4/TCP Protocol
    server.bind((host, port))   
    server.listen()
    print(f"[SERVER STARTED] Listening on {host}:{port}")

    while True:
        client, addr = server.accept()
        thread = threading.Thread(target=handle_client, args=(client, addr))
        thread.start()

# Run the server
if __name__ == "__main__":
    start_server()
