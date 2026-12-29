import socket
from datetime import datetime

HOST = "127.0.0.1"   # only your own computer can connect
PORT = 2222

def log(text):
    line = f"{datetime.now():%Y-%m-%d %H:%M:%S} | {text}"
    print(line)
    with open("honeypot.log", "a") as f:
        f.write(line + "\n")

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.bind((HOST, PORT))
    server.listen()
    server.settimeout(1)
    print(f"Honeypot listening on port {PORT}. Press Ctrl+C to stop.")

    try:
        while True:
            try:
                conn, addr = server.accept()
            except TimeoutError:
                continue
            with conn:
                conn.settimeout(3)
                log(f"Connection from {addr[0]}:{addr[1]}")
                try:
                    conn.sendall(b"Login: ")
                    data = conn.recv(1024)
                    if data:
                        log(f"Received: {data[:100]!r}")
                except OSError:
                    log("No data received")
    except KeyboardInterrupt:
        print("\nHoneypot stopped.")