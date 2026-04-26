import socket
import threading
from cryptography.fernet import Fernet

key = Fernet.generate_key()
cipher = Fernet(key)
print("Encryption Key (share exactly with client):", key.decode())

HOST = '0.0.0.0'
PORT = 9999
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)
print(f"Server listening on {HOST}:{PORT} ...")

conn, addr = server.accept()
print(f"Connected by {addr}")

def receive_messages():
    try:
        while True:
            data = conn.recv(4096)
            if not data:
                print("Connection closed by client.")
                break
            decrypted = cipher.decrypt(data).decode()
            print(f"\nClient: {decrypted}")
    except Exception as e:
        print("Receive error:", e)
    finally:
        conn.close()

def send_messages():
    try:
        while True:
            msg = input()
            if msg.lower() == "/quit":
                conn.close()
                break
            encrypted = cipher.encrypt(msg.encode())
            conn.sendall(encrypted)
    except Exception as e:
        print("Send error:", e)

recv_thread = threading.Thread(target=receive_messages, daemon=True)
send_thread = threading.Thread(target=send_messages, daemon=True)
recv_thread.start()
send_thread.start()

recv_thread.join()
send_thread.join()
print("Server shutting down.")