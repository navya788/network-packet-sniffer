from scapy.all import sniff, IP

print("Sniffer starting...")

sniff(
    prn=lambda p: print(p[IP].src, "->", p[IP].dst) if p.haslayer(IP) else None,
    count=5
)