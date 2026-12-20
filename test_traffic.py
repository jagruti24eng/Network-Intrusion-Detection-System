import socket

print("NIDS Test Started")

for port in [22, 80]:
    try:
        s = socket.socket()
        s.settimeout(2)
        s.connect(("127.0.0.1", port))
        print(f"Connection attempted on port {port}")
        s.close()
    except Exception:
        print(f"Test attempted on port {port}")

print("NIDS Test Completed")
