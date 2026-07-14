from scapy.all import sniff, IP, TCP, UDP, ICMP

def packet_callback(packet):
    if IP in packet:
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        proto = packet[IP].proto
        
        proto_name = "Unknown"
        if proto == 6:
            proto_name = "TCP"
        elif proto == 17:
            proto_name = "UDP"
        elif proto == 1:
            proto_name = "ICMP"

        print(f"\n[+] New Packet Captured:")
        print(f"    Source IP:      {src_ip}")
        print(f"    Destination IP: {dst_ip}")
        print(f"    Protocol:       {proto_name} ({proto})")
        
        if packet.haslayer(TCP) or packet.haslayer(UDP):
            payload = bytes(packet[IP].payload)
            readable_payload = "".join([chr(b) if 32 <= b < 127 else '.' for b in payload])
            if readable_payload.strip("."):
                print(f"    Payload Data:   {readable_payload[:100]}...")

print("=== Network Packet Sniffer Started ===")
print("Listening for network traffic... Press Ctrl+C to stop.")

try:
    sniff(prn=packet_callback, store=False)
except PermissionError:
    print("\n[!] Error: Please run this script with Administrator privileges!")
except Exception as e:
    print(f"\n[!] An error occurred: {e}")