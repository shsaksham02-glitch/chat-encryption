import socket
import threading
from cryptography.fernet import Fernet

key_input = input("Enter encryption key (paste from server): ").strip().encode()
cipher = Fernet(key_input)

HOST = '127.0.0.1'
PORT = 9999
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))
print(f"Connected to server at {HOST}:{PORT}")

def receive_messages():
    try:
        while True:
            data = client.recv(4096)
            if not data:
                print("Connection closed by server.")
                break
            decrypted = cipher.decrypt(data).decode()
            print(f"\nServer: {decrypted}")
    except Exception as e:
        print("Receive error:", e)
    finally:
        client.close()

def send_messages():
    try:
        while True:
            msg = input()
            if msg.lower() == "/quit":
                client.close()
                break
            encrypted = cipher.encrypt(msg.encode())
            client.sendall(encrypted)
    except Exception as e:
        print("Send error:", e)

recv_thread = threading.Thread(target=receive_messages, daemon=True)
send_thread = threading.Thread(target=send_messages, daemon=True)
recv_thread.start()
send_thread.start()

recv_thread.join()
send_thread.join()
print("Client shutting down.")