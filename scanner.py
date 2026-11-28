import socket
from concurrent.futures import ThreadPoolExecutor

target = input("Enter target (e.g. 127.0.0.1): ")

try:
    start = int(input("Start port: "))
    end = int(input("End port: "))
except ValueError:
    print("Please enter numbers only, like 1 and 1024.")
    raise SystemExit

def scan_port(port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)
    result = s.connect_ex((target, port))
    s.close()
    if result == 0:
        try:
            service = socket.getservbyport(port)
        except OSError:
            service = "unknown"
        return (port, service)
    return None

print(f"Scanning {target} from port {start} to {end}...")

with ThreadPoolExecutor(max_workers=100) as executor:
    results = executor.map(scan_port, range(start, end + 1))

for r in results:
    if r:
        print(f"Port {r[0]} is OPEN ({r[1]})")

print("Done.")