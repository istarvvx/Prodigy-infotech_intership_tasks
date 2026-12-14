# 🌐 Network Packet Analyzer Using Python

## 📌 Project Overview

The **Network Packet Analyzer** is a Python-based cybersecurity project developed as part of my ongoing **Cybersecurity Internship at Prodigy InfoTech**.

The project uses the Scapy library to capture and inspect network packets, helping users understand network communication and analyze traffic at the packet level.

It is designed to identify different network protocols, display packet information, maintain traffic statistics, and highlight potentially suspicious network activity.

## 🎯 Project Objectives

- Understand network packet analysis and traffic monitoring.
- Explore packet capturing using Python and Scapy.
- Identify and analyze common network protocols.
- Inspect source and destination IP addresses.
- Monitor network traffic for potentially suspicious activity.
- Understand how packet analysis contributes to network security and threat detection.

## ⚙️ Features

The analyzer is designed around the following capabilities:

- **Packet Analysis:** Inspect captured network packets.
- **Protocol Identification:** Identify TCP, UDP, ICMP, ARP, and other IP traffic.
- **IP Address Monitoring:** Extract source and destination IP addresses.
- **Port Inspection:** Examine TCP and UDP port information.
- **Suspicious Port Detection:** Flag traffic directed toward predefined potentially sensitive ports.
- **Traffic Statistics:** Maintain packet counts and protocol statistics.
- **PCAP Support:** Designed to save captured traffic in PCAP format for further investigation.
- **Interface Selection:** Includes planned command-line options for selecting network interfaces.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Core programming language |
| Scapy | Network packet capturing and analysis |
| argparse | Command-line argument handling |
| termcolor | Colored terminal output |
| Counter | Protocol statistics |
| defaultdict | Source IP traffic tracking |

## 📡 Supported Network Protocols

| Protocol | Information Analyzed |
|---|---|
| TCP | Source port, destination port, TCP flags |
| UDP | Source port and destination port |
| ICMP | Source IP, destination IP, ICMP type |
| ARP | Source and destination IP addresses |
| IP | General IP protocol information |

## 🚨 Suspicious Port Monitoring

The project includes a predefined list of ports that may be associated with potentially suspicious services or activity.

```python
SUSPICIOUS_PORTS = {
    4444, 5555, 31337, 1337,
    6666, 8081, 23, 2323
}
```

When TCP traffic is directed toward one of these destination ports, the analyzer prepares an alert.

**Note:** A connection involving one of these ports does not automatically indicate malicious activity. Further investigation is necessary.

## 📂 Project Structure

```text
Task05-Network-Packet-Analyzer/
│
├── Task05-packet_sniffer.py
├── captured_traffic.pcap
└── README.md
```

*Note: The PCAP file is generated when packet capture and saving functionality is implemented and executed.*

## 🚀 Getting Started

### Prerequisites

- Python 3.x
- Linux operating system (Kali Linux recommended)
- Root or appropriate packet-capture permissions

### 1. Clone the Repository

```bash
git clone https://github.com/istarvvx/Prodigy-infotech_intership_tasks.git
```

### 2. Navigate to the Project Directory

```bash
cd Task05-Network-Packet-Analyzer
```

### 3. Install Dependencies

Install Scapy:

```bash
pip install scapy
```

Install termcolor:

```bash
pip install termcolor
```

Alternatively:

```bash
pip install scapy termcolor
```

### 4. Run the Project

The intended execution examples are:

```bash
sudo python3 Task05-packet_sniffer.py
```

Additional planned command-line examples:

```bash
sudo python3 Task05-packet_sniffer.py --list-interfaces
```

```bash
sudo python3 Task05-packet_sniffer.py -i wlan0
```

```bash
sudo python3 Task05-packet_sniffer.py -i eth0 -f "tcp or udp"
```

```bash
sudo python3 Task05-packet_sniffer.py -i wlan0 -c 200 -o test_capture.pcap
```

*These command-line options describe the intended interface; they require the corresponding capture and argument-parsing functionality to be completed in the script.*

## 📚 Key Learnings

Through this project, I explored:

- Network packet capturing and inspection.
- Working with the Scapy library.
- Understanding TCP, UDP, ICMP, and ARP protocols.
- Analyzing IP addresses and port information.
- Identifying potentially suspicious network traffic.
- Understanding PCAP files and packet analysis workflows.
- Applying Python programming to network security.

## 🔒 Ethical Considerations & Disclaimer

This project is developed strictly for educational and cybersecurity learning purposes.

- Capture network traffic only on systems and networks you own or have explicit authorization to monitor.
- Do not intercept private communications without permission.
- Handle captured PCAP files responsibly, as they may contain sensitive information.
- Use the tool in controlled laboratory environments whenever possible.

---

⭐ If you find this project interesting, feel free to explore my other cybersecurity projects!

**Learning | Building | Securing**
