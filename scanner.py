import socket

target = input("Enter target (e.g. 127.0.0.1): ")
print(f"Scanning {target}...")

for port in range(1, 8000):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)
    if s.connect_ex((target, port)) == 0:
        print(f"Port {port} is OPEN")
    s.close()

print("Done.")