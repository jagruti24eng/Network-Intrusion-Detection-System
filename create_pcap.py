import struct
import socket
import time

def checksum(data):
    if len(data) % 2:
        data += b'\0'
    total = sum(struct.unpack("!%dH" % (len(data)//2), data))
    while total >> 16:
        total = (total & 0xffff) + (total >> 16)
    return (~total) & 0xffff

def ip_packet(protocol, payload, src, dst):
    header = struct.pack(
        "!BBHHHBBH4s4s",
        0x45, 0, 20 + len(payload), 1, 0,
        64, protocol, 0,
        socket.inet_aton(src), socket.inet_aton(dst)
    )
    c = checksum(header)
    header = header[:10] + struct.pack("!H", c) + header[12:]
    return header + payload

def tcp_packet(dst_port, data):
    tcp = struct.pack(
        "!HHLLBBHHH",
        12345, dst_port, 1, 0,
        5 << 4, 0x02, 8192, 0, 0
    )
    return ip_packet(6, tcp + data, "192.0.2.10", "192.0.2.20")

def icmp_packet():
    payload = struct.pack("!BBHHH", 8, 0, 0, 1, 1)
    c = checksum(payload)
    payload = payload[:2] + struct.pack("!H", c) + payload[4:]
    return ip_packet(1, payload, "192.0.2.10", "192.0.2.20")

packets = [
    icmp_packet(),
    tcp_packet(22, b""),
    tcp_packet(80, b"GET / HTTP/1.0\r\n\r\n")
]

with open("test_traffic.pcap", "wb") as f:
    f.write(struct.pack("<IHHIIII", 0xa1b2c3d4, 2, 4, 0, 0, 65535, 1))
    for packet in packets:
        f.write(struct.pack("<IIII", int(time.time()), 0, len(packet), len(packet)))
        f.write(packet)

print("Test PCAP created successfully!")
print("Total packets:", len(packets))
