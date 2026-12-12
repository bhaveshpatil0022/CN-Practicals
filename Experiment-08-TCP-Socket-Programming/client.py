import socket
import threading

def receive(s):
    while True:
        data = s.recv(1024).decode()
        if not data or data.lower() == "exit":
            break
        print("From server:", data)

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect(("127.0.0.1", 5000))

print("Connected to server")

threading.Thread(target=receive, args=(s,), daemon=True).start()

while True:
    msg = input()
    s.send(msg.encode())
    if msg.lower() == "exit":
        break

s.close()
