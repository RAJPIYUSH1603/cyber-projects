import socket
import time
from concurrent.futures import ThreadPoolExecutor

target = "127.0.0.1"   # your own computer

def check_port(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(0.5)
        return port if s.connect_ex((target, port)) == 0 else None

def service_name(port):
    try:
        return socket.getservbyport(port, "tcp")
    except OSError:
        return "unknown"

start = int(input("Start port: "))
end = int(input("End port: "))

print(f"Scanning {target}...")
began = time.time()

with ThreadPoolExecutor(max_workers=100) as pool:
    results = pool.map(check_port, range(start, end + 1))
    open_ports = [p for p in results if p is not None]

for port in open_ports:
    print(f"Port {port} is OPEN ({service_name(port)})")

print(f"Done. {len(open_ports)} open port(s) in {time.time() - began:.1f} seconds.")