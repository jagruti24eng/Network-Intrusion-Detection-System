import struct
import socket
import time

def checksum(data):
    if len(data) % 2:
        data += b'\0'
    total = sum(struct.unpack("!%dH" % (len(data)//2), data))
    while total >> 16:
        total = (total & 65535) + (total >> 16)
    return (~total) & 65535

def make_ip(proto, payload):
    src = socket.inet_aton("192.0.2.10")
    dst = socket.inet_aton("192.0.2.20")
    h = struct.pack("!BBHHHBBH4s4s", 69, 0, 20+len(payload), 1, 0, 64, proto, 0, src, dst)
    h = h[:10] + struct.pack("!H", checksum(h)) + h[12:]
    return h + payload

def ethernet(packet):
    return bytes.fromhex("0200000000020200000000010800") + packet

packets = []

icmp = struct.pack("!BBHHH", 8, 0, 0, 1, 1)
icmp = icmp[:2] + struct.pack("!H", checksum(icmp)) + icmp[4:]
packets.append(ethernet(make_ip(1, icmp)))

tcp = struct.pack("!HHLLBBHHH", 12345, 22, 1, 0, 80, 2, 8192, 0, 0)
packets.append(ethernet(make_ip(6, tcp)))

tcp = struct.pack("!HHLLBBHHH", 12345, 80, 1, 0, 80, 2, 8192, 0, 0)
packets.append(ethernet(make_ip(6, tcp)))

with open("test_traffic.pcap", "wb") as f:
    f.write(struct.pack("<IHHIIII", 0xa1b2c3d4, 2, 4, 0, 0, 65535, 1))
    for p in packets:
        f.write(struct.pack("<IIII", int(time.time()), 0, len(p), len(p)))
        f.write(p)

print("Corrected Ethernet PCAP created!")
print("Packets:", len(packets))
