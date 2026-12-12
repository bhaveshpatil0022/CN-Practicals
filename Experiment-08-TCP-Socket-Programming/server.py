import socket
import threading

def receive(conn):
    while True:
        data = conn.recv(1024).decode()
        if not data or data.lower() == "exit":
            break
        print("From client:", data)

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind(("127.0.0.1", 5000))
s.listen(1)

print("Server listening...")
conn, addr = s.accept()
print("Connected to:", addr)

threading.Thread(target=receive, args=(conn,), daemon=True).start()

while True:
    msg = input()
    conn.send(msg.encode())
    if msg.lower() == "exit":
        break

conn.close()
s.close()
