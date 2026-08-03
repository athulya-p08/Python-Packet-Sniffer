import time
import csv
from datetime import datetime
from scapy.all import *

# ----------------------------
# Python Packet Sniffer
# ----------------------------

print("=" * 40)
print("Python Packet Sniffer")
print("=" * 40)

# Number of packets
try:
    packet_count = int(input("Enter number of packets to capture: "))
except ValueError:
    print("Please enter a valid number.")
    exit()

print(f"\nCapturing {packet_count} packets...\n")

# Start timing
start_time = time.time()
current_time = datetime.now()

# Capture packets
packets = sniff(count=packet_count)

# End timing
end_time = time.time()
capture_time = end_time - start_time

print("\nCapture Completed\n")

# ----------------------------
# Create Report Files
# ----------------------------

report = open("reports/packet_log.txt", "w")

csv_file = open("reports/packet_log.csv", "w", newline="")
csv_writer = csv.writer(csv_file)

csv_writer.writerow([
    "Protocol",
    "Source IP",
    "Destination IP",
    "Source Port",
    "Destination Port",
    "Packet Length"
])

# Helper function
def output(text):
    print(text)
    report.write(text + "\n")

# Report Header
report.write("PACKET SNIFFER REPORT\n")
report.write("=" * 50 + "\n\n")

report.write(f"Capture Date : {current_time.strftime('%d-%m-%Y')}\n")
report.write(f"Capture Time : {current_time.strftime('%I:%M:%S %p')}\n\n")

# Counters
tcp_count = 0
udp_count = 0
icmp_count = 0
arp_count = 0
other_count = 0

# ----------------------------
# Process Packets
# ----------------------------

for packet in packets:

    report.write("-" * 50 + "\n")

    # Default values
    protocol = "OTHER"
    source_ip = "-"
    destination_ip = "-"
    source_port = "-"
    destination_port = "-"

    # Detect protocol
    if packet.haslayer(TCP):
        protocol = "TCP"
        tcp_count += 1
        source_port = packet[TCP].sport
        destination_port = packet[TCP].dport

    elif packet.haslayer(UDP):
        protocol = "UDP"
        udp_count += 1
        source_port = packet[UDP].sport
        destination_port = packet[UDP].dport

    elif packet.haslayer(ICMP):
        protocol = "ICMP"
        icmp_count += 1

    elif packet.haslayer(ARP):
        protocol = "ARP"
        arp_count += 1

    else:
        other_count += 1

    # Get IP addresses
    if packet.haslayer(IP):
        source_ip = packet[IP].src
        destination_ip = packet[IP].dst

    # Display on Terminal
    print("-" * 50)
    print(f"Protocol         : {protocol}")
    print(f"Source IP        : {source_ip}")
    print(f"Destination IP   : {destination_ip}")

    if protocol == "TCP" or protocol == "UDP":
        print(f"Source Port      : {source_port}")
        print(f"Destination Port : {destination_port}")

    print(f"Packet Length    : {len(packet)} bytes")
    print("-" * 50)

    # Write to Report
    report.write(f"Protocol         : {protocol}\n")
    report.write(f"Source IP        : {source_ip}\n")
    report.write(f"Destination IP   : {destination_ip}\n")

    if protocol == "TCP" or protocol == "UDP":
        report.write(f"Source Port      : {source_port}\n")
        report.write(f"Destination Port : {destination_port}\n")

    report.write(f"Packet Length    : {len(packet)} bytes\n")
    report.write("-" * 50 + "\n\n")

    # Write CSV
    csv_writer.writerow([
        protocol,
        source_ip,
        destination_ip,
        source_port,
        destination_port,
        len(packet)
    ])

# ----------------------------
# Summary
# ----------------------------

output("=" * 50)
output("CAPTURE SUMMARY")
output("=" * 50)

output(f"TCP Packets      : {tcp_count}")
output(f"UDP Packets      : {udp_count}")
output(f"ICMP Packets     : {icmp_count}")
output(f"ARP Packets      : {arp_count}")
output(f"Other Packets    : {other_count}")
output(f"Total Packets    : {len(packets)}")
output(f"Capture Time     : {capture_time:.2f} seconds")

report.write("\nReport Generated Successfully\n")

report.close()
csv_file.close()

print("\nReport Generated Successfully")
print("packet_log.txt saved")
print("packet_log.csv saved")