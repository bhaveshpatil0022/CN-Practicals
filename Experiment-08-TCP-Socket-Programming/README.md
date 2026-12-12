# Experiment 8: TCP Socket Programming

Terminal 1 - Server

```text
nano server.py
```

(Paste the server program.)

```text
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
```

(Save and exit.)

```text
python3 server.py
```

Terminal 2 - Client

```text
nano client.py
```

(Paste the client program.)

```text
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
```

(Save and exit.)

```text
python3 client.py
```

(Exchange messages between both terminals. Always start the server first. Type exit or press Ctrl + C to terminate.)
