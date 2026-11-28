import socket

target = input("Enter target (e.g. 127.0.0.1): ")
start = int(input("Start port: "))
end = int(input("End port: "))

print(f"Scanning {target} from port {start} to {end}...")

for port in range(start, end + 1):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)
    if s.connect_ex((target, port)) == 0:
        try:
            service = socket.getservbyport(port)
        except OSError:
            service = "unknown"
        print(f"Port {port} is OPEN ({service})")
    s.close()

print("Done.")
