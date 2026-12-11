import socket
import threading
 
HOST = '127.0.0.1'   # localhost (change to server's IP for a real network)
PORT = 5050           # port number to listen on
 
 
def receive_messages(conn):
    """Continuously receive messages from the client and display them."""
    while True:
        try:
            data = conn.recv(1024).decode('utf-8')
            if not data or data.lower() == 'bye':
                print("\n[Client has disconnected]")
                conn.close()
                break
            print(f"\nClient: {data}\nServer: ", end="")
        except:
            break
 
 
def send_messages(conn):
    """Continuously read input from the server user and send it to the client."""
    while True:
        message = input()
        try:
            conn.sendall(message.encode('utf-8'))
            if message.lower() == 'bye':
                print("[You ended the chat]")
                conn.close()
                break
        except:
            break
 
 
def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((HOST, PORT))
    server_socket.listen(1)
    print(f"Server started on {HOST}:{PORT}")
    print("Waiting for a client to connect...")
 
    conn, addr = server_socket.accept()
    print(f"Client connected from {addr}")
    print("Type your message and press Enter to chat. Type 'bye' to end.\n")
    print("Server: ", end="")
 
    # Run sending and receiving in separate threads so both can
    # happen at the same time (full-duplex chat)
    recv_thread = threading.Thread(target=receive_messages, args=(conn,))
    send_thread = threading.Thread(target=send_messages, args=(conn,))
 
    recv_thread.start()
    send_thread.start()
 
    recv_thread.join()
    send_thread.join()
 
    server_socket.close()
    print("Server closed.")
 
 
if __name__ == "__main__":
    start_server()
