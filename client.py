import socket
import threading
 
HOST = '127.0.0.1'   # server's IP address (127.0.0.1 for same machine)
PORT = 5050            # must match the server's port
 
 
def receive_messages(sock):
    """Continuously receive messages from the server and display them."""
    while True:
        try:
            data = sock.recv(1024).decode('utf-8')
            if not data or data.lower() == 'bye':
                print("\n[Server has ended the chat]")
                sock.close()
                break
            print(f"\nServer: {data}\nClient: ", end="")
        except:
            break
 
 
def send_messages(sock):
    """Continuously read input from the client user and send it to the server."""
    while True:
        message = input()
        try:
            sock.sendall(message.encode('utf-8'))
            if message.lower() == 'bye':
                print("[You ended the chat]")
                sock.close()
                break
        except:
            break
 
 
def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((HOST, PORT))
    print(f"Connected to server at {HOST}:{PORT}")
    print("Type your message and press Enter to chat. Type 'bye' to end.\n")
    print("Client: ", end="")
 
    # Run sending and receiving in separate threads so both can
    # happen at the same time (full-duplex chat)
    recv_thread = threading.Thread(target=receive_messages, args=(client_socket,))
    send_thread = threading.Thread(target=send_messages, args=(client_socket,))
 
    recv_thread.start()
    send_thread.start()
 
    recv_thread.join()
    send_thread.join()
 
    print("Client closed.")
 
 
if __name__ == "__main__":
    start_client()
