#!/usr/bin/env python3
"""
Network Packet Analyzer
Capture and inspect network traffic with Scapy.

Examples:
  sudo python3 networkpacketanalyzer.py  # auto-detect interface
  sudo python3 networkpacketanalyzer.py -i wlan0
  sudo python3 networkpacketanalyzer.py -i eth0 -f "tcp or udp"
  sudo python3 networkpacketanalyzer.py --list-interfaces
  sudo python3 networkpacketanalyzer.py -i wlan0 -c 200 -o test_capture.pcap
"""

import argparse
import sys
from collections import Counter, defaultdict
from datetime import datetime

try:
    from scapy.all import (
        sniff, IP, TCP, UDP, ICMP, DNS, DNSQR, Raw, ARP,
        wrpcap, get_if_list, conf,
    )
except ImportError:
    print("Error: Scapy is not installed. Install it with: python -m pip install scapy")
    sys.exit(1)

try:
    from termcolor import colored
except ImportError:
    # Color is optional; the analyzer still works without termcolor.
    def colored(text, *_args, **_kwargs):
        return text


# -------------------- Configuration --------------------

PCAP_FILE = "captured_traffic.pcap"
SUSPICIOUS_PORTS = {4444, 5555, 31337, 1337, 6666, 8081, 23, 2323}
MAX_PACKETS_PER_IP = 100

packet_count = 0
protocol_stats = Counter()
source_packet_counts = defaultdict(int)
packet_list = []
alerted_high_volume_ips = set()
start_time = datetime.now()


def analyze_packet(packet):
    """Display a concise summary and update capture statistics."""
    global packet_count

    packet_count += 1
    packet_list.append(packet)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    source_ip = None
    alert = None

    if IP in packet:
        ip = packet[IP]
        source_ip, destination_ip = ip.src, ip.dst

        if TCP in packet:
            tcp = packet[TCP]
            protocol = "TCP"
            summary = (
                f"TCP | {source_ip}:{tcp.sport} -> "
                f"{destination_ip}:{tcp.dport} | Flags: {tcp.flags}"
            )
            if tcp.dport in SUSPICIOUS_PORTS:
                alert = f"Traffic directed to potentially sensitive port {tcp.dport}."
        elif UDP in packet:
            udp = packet[UDP]
            protocol = "UDP"
            summary = (
                f"UDP | {source_ip}:{udp.sport} -> "
                f"{destination_ip}:{udp.dport}"
            )
        elif ICMP in packet:
            protocol = "ICMP"
            summary = (
                f"ICMP | {source_ip} -> {destination_ip} | "
                f"Type: {packet[ICMP].type}"
            )
        else:
            protocol = f"IP-{ip.proto}"
            summary = f"IP | {source_ip} -> {destination_ip} | Protocol: {ip.proto}"

        source_packet_counts[source_ip] += 1

    elif ARP in packet:
        protocol = "ARP"
        arp = packet[ARP]
        summary = f"ARP | {arp.psrc} -> {arp.pdst}"
