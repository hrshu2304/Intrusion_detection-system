"""
Simple Network Intrusion Detection System (IDS)
Uses Scapy to capture network packets and detect suspicious activity
"""

from scapy.all import sniff, IP, TCP, UDP, ICMP
from collections import defaultdict
import datetime
from time import time
import signal
import sys

# Configuration
PACKET_THRESHOLD = 10  # Alert if more than 10 packets from same IP in 10 seconds
TIME_WINDOW = 10  # Time window in seconds
SUSPICIOUS_PORTS = [
    22, 23, 445, 135, 139, 21, 25, 53, 69, 111, 135, 139, 161, 162, 
    389, 445, 512, 513, 514, 3306, 5432, 27017, 6379, 9200, 3389
]
LOG_FILE = "ids_alerts.txt"

# Data structures to track activity
ip_packet_count = defaultdict(list)  # {IP: [timestamp1, timestamp2, ...]}
unique_ips = set()
total_packets = 0
should_stop = False  # Flag to stop packet capture


def log_alert(message):
    """
    Log alert message to both console and file
    
    Args:
        message (str): Alert message to log
    """
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_message = f"[{timestamp}] {message}"
    
    # Print to console
    print(log_message)
    
    # Append to log file
    try:
        with open(LOG_FILE, "a") as f:
            f.write(log_message + "\n")
    except Exception as e:
        print(f"Error writing to log file: {e}")


def check_suspicious_activity(src_ip, dst_ip, protocol, port):

    current_time = time()
    
    # Rule 1: Check for too many packets from same IP (possible DoS attack)
    # Track timestamps of packets from this IP
    ip_packet_count[src_ip].append(current_time)
    
    # Remove old timestamps outside the time window
    ip_packet_count[src_ip] = [
        ts for ts in ip_packet_count[src_ip] 
        if current_time - ts <= TIME_WINDOW
    ]
    
    # Alert if threshold exceeded
    if len(ip_packet_count[src_ip]) > PACKET_THRESHOLD:
        log_alert(
            f"[DoS ALERT] Excessive packets from {src_ip}: "
            f"{len(ip_packet_count[src_ip])} packets in {TIME_WINDOW}s"
        )
    
    # Rule 2: Check for suspicious ports
    if port > 0 and port in SUSPICIOUS_PORTS:
        log_alert(
            f"[PORT ALERT] Suspicious port {port} detected | "
            f"Source: {src_ip} | Destination: {dst_ip} | Protocol: {protocol}"
        )


def packet_callback(packet):
    """
    Callback function executed for each captured packet
    Extracts packet information and checks for suspicious activity
    
    Args:
        packet: Scapy packet object
    """
    global total_packets, unique_ips
    
    total_packets += 1
    
    # Check if packet has IP layer
    if IP in packet:
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        protocol = packet[IP].proto
        
        # Track unique IPs
        unique_ips.add(src_ip)
        unique_ips.add(dst_ip)
        
        # Map protocol number to name
        protocol_name = "Other"
        port = 0
        
        if protocol == 6:  # TCP
            protocol_name = "TCP"
            if TCP in packet:
                port = packet[TCP].dport
        elif protocol == 17:  # UDP
            protocol_name = "UDP"
            if UDP in packet:
                port = packet[UDP].dport
        elif protocol == 1:  # ICMP
            protocol_name = "ICMP"
        
        # Print packet info (first 50 packets for demo)
        if total_packets <= 50:
            print(
                f"Packet #{total_packets}: "
                f"{src_ip} -> {dst_ip} | "
                f"Protocol: {protocol_name}" +
                (f" | Port: {port}" if port > 0 else "")
            )
        
        # Check for suspicious activity
        check_suspicious_activity(src_ip, dst_ip, protocol_name, port)


def stop_filter(packet):
    """
    Stop filter function for sniff()
    Returns True when it's time to stop capturing
    """
    return should_stop


def signal_handler(sig, frame):
    """
    Handle Ctrl+C signal (SIGINT)
    Gracefully stop packet capture
    """
    global should_stop
    print("\n\n[!] Stopping IDS...")
    should_stop = True


def start_ids():
    """
    Start the IDS - begin capturing and analyzing network packets
    """
    global should_stop
    should_stop = False
    
    # Register signal handler for Ctrl+C
    signal.signal(signal.SIGINT, signal_handler)
    
    print("=" * 70)
    print("Network Intrusion Detection System (IDS) Started")
    print("=" * 70)
    print(f"Logging alerts to: {LOG_FILE}")
    print(f"Suspicious ports being monitored: {len(SUSPICIOUS_PORTS)}")
    print(f"DoS Threshold: {PACKET_THRESHOLD} packets in {TIME_WINDOW}s")
    print("\nCapturing packets... (Press Ctrl+C to stop)\n")
    
    try:
        # Start sniffing packets with timeout and stop filter
        # timeout=1 makes it responsive to Ctrl+C
        # stop_filter checks should_stop flag
        sniff(
            prn=packet_callback, 
            store=False,
            timeout=1,
            stop_filter=stop_filter
        )
    
    except KeyboardInterrupt:
        pass
    except Exception as e:
        print(f"[!] Error during packet capture: {e}")
    finally:
        print_summary()


def print_summary():
    """
    Print summary statistics and save final summary to log file
    """
    print("\n" + "=" * 70)
    print("IDS Summary Statistics")
    print("=" * 70)
    print(f"Total packets captured: {total_packets}")
    print(f"Unique IPs detected: {len(unique_ips)}")
    print(f"Alerts logged to: {LOG_FILE}")
    
    # Save summary to log file
    try:
        with open(LOG_FILE, "a") as f:
            f.write("\n" + "=" * 70 + "\n")
            f.write("IDS Summary Statistics\n")
            f.write("=" * 70 + "\n")
            f.write(f"Total packets captured: {total_packets}\n")
            f.write(f"Unique IPs detected: {len(unique_ips)}\n")
            f.write("=" * 70 + "\n")
    except Exception as e:
        print(f"Error writing summary to log file: {e}")
    
    print("\nIDS stopped.")
    sys.exit(0)  # Ensure the program exits


if __name__ == "__main__":
    # Initialize log file with start time
    try:
        with open(LOG_FILE, "a") as f:
            f.write("\n" + "=" * 70 + "\n")
            f.write(f"IDS Started at: {datetime.datetime.now()}\n")
            f.write("=" * 70 + "\n")
    except Exception as e:
        print(f"Error initializing log file: {e}")
    
    # Start the IDS
    start_ids()
