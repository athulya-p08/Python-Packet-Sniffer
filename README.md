# Python Packet Sniffer

## Overview

This project is a Python-based network packet sniffer developed using the Scapy library. It captures live network packets and extracts useful information such as protocol type, IP addresses, port numbers, and packet length. The captured information is displayed on the terminal and saved into TXT and CSV reports.

---

## Features

- Capture live network packets
- Detect TCP, UDP, ICMP and ARP packets
- Display source and destination IP addresses
- Display source and destination port numbers
- Display packet length
- Generate `packet_log.txt`
- Generate `packet_log.csv`
- Display packet capture summary
- Measure packet capture time

---

## Technologies Used

- Python
- Scapy
- Networking
- TCP/IP
- File Handling

---

## Project Structure

```text
Python-Packet-Sniffer
│
├── packet_sniffer.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── reports
│   ├── packet_log.txt
│   └── packet_log.csv
│
└── screenshots
    ├── terminal_output.png
    ├── report_output.png
    └── wireshark_capture.png
```

---

## Installation

```bash
pip install -r requirements.txt
```

---

## Run the Project

```bash
python packet_sniffer.py
```

---

## Sample Output

```text
========================================
Python Packet Sniffer
========================================

Capturing 10 packets...

Capture Completed

Protocol            : TCP
Source IP           : 20.50.xxx.xxx
Destination IP      : 192.168.xxx.xxx
Source Port         : 443
Destination Port    : 60600
Packet Length       : 66 bytes

========================================
CAPTURE SUMMARY
========================================

TCP Packets      : 10
UDP Packets      : 0
ICMP Packets     : 0
ARP Packets      : 0
Other Packets    : 0
Total Packets    : 10
Capture Time     : 0.60 seconds

Report Generated Successfully
```

---

## Screenshots

### Terminal Output

![Terminal Output](screenshots/terminal_output.png)

---

### Packet Log

![Packet Log](screenshots/report_output.png)

---

### Wireshark Capture

![Wireshark Capture](screenshots/wireshark_capture.png)

---

## Learning Outcomes

- Packet sniffing using Scapy
- TCP/IP protocol analysis
- Network packet inspection
- IP address and port extraction
- Protocol identification
- File handling using TXT and CSV reports
- Basic network traffic analysis

---

## Author

**Athulya**

M.Sc. Computer Science  
Cybersecurity Enthusiast