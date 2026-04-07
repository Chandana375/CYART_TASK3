from scapy.all import IP, TCP, send
import time

target_ip = "127.0.0.1"
ports = range(20, 40)

print("Starting SYN scan...")

for port in ports:
    packet = IP(dst=target_ip) / TCP(dport=port, flags="S")
    send(packet, verbose=False)
    print(f"Sent SYN to port {port}")
    time.sleep(0.5)

print("Scan complete.")
