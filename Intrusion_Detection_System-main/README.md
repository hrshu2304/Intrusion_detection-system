# Network Intrusion Detection System (IDS) - Simple Implementation

A beginner-friendly Network Intrusion Detection System built with Python and Scapy that captures and analyzes network packets for suspicious activity.

## Features

✅ **Packet Capture** - Continuously captures network packets using Scapy
✅ **Protocol Extraction** - Extracts Source IP, Destination IP, Protocol, and Port
✅ **DoS Detection** - Alerts when too many packets come from the same IP
✅ **Port Monitoring** - Detects suspicious ports commonly used in attacks
✅ **Real-time Alerts** - Prints alerts to console immediately
✅ **Persistent Logging** - Saves all alerts to `ids_alerts.txt`
✅ **Simple Code** - Single Python file, easy to understand and modify
✅ **Streamlit Dashboard** - Beautiful web-based monitoring interface (NEW!)
✅ **Real-time Visualization** - Charts, metrics, and alert statistics

## Installation

### Prerequisites
- Python 3.6+
- Administrator/Root privileges (required for packet capture)

### Setup

1. **Install Scapy:**
   ```bash
   pip install scapy
   ```

2. **Install Streamlit (for dashboard):**
   ```bash
   pip install streamlit plotly pandas
   ```

3. **On Windows (if you get pcap errors):**
   - Download WinPcap or Npcap from: https://nmap.org/npcap/
   - Install it on your system

4. **On Linux/Mac:**
   - Usually pre-installed; if not:
   ```bash
   sudo apt-get install libpcap-dev  # Ubuntu/Debian
   ```

## Usage

### Command Line (Terminal)

Run the IDS:

```bash
# Windows (requires Administrator)
python ids_system.py

# Linux/Mac (requires sudo)
sudo python3 ids_system.py
```

The system will:
1. Display captured packets in real-time
2. Print alerts when suspicious activity is detected
3. Log all alerts to `ids_alerts.txt`
4. Display summary statistics when you press Ctrl+C

### Web Dashboard (Streamlit)

For a beautiful real-time monitoring interface:

```bash
# Install Streamlit (first time only)
pip install streamlit plotly pandas

# Option 1: Run backend + frontend together (Recommended)
python run_full_ids.py

# Option 2: Run frontend separately (if backend already running)
streamlit run ids_frontend.py
```

The dashboard will open at `http://localhost:8501` with:
- 📊 Real-time metrics and statistics
- 📈 Alert distribution charts
- 🚨 Recent alerts display
- 📋 Complete alert history
- 📥 Download alerts feature

See [FRONTEND_GUIDE.md](FRONTEND_GUIDE.md) for detailed dashboard documentation.

## 📁 Project Structure

```
IDS/
├── ids_system.py           # Main IDS backend (packet capture)
├── ids_frontend.py         # Streamlit web dashboard
├── run_full_ids.py         # Launcher for backend + frontend
├── setup.py                # Dependency installer
├── ids_alerts.txt          # Alert log (auto-generated)
├── README.md               # This file
├── FRONTEND_GUIDE.md       # Dashboard documentation
└── TESTING_GUIDE.md        # Testing and configuration guide
```

## Configuration

Edit these variables in `ids_system.py` to customize detection:

```python
PACKET_THRESHOLD = 10        # Alert if >10 packets from same IP in 10s
TIME_WINDOW = 10             # Time window in seconds
SUSPICIOUS_PORTS = [...]     # List of ports to monitor
LOG_FILE = "ids_alerts.txt"  # Log file name
```

## Sample Output

### Console Output:
```
======================================================================
Network Intrusion Detection System (IDS) Started
======================================================================
Logging alerts to: ids_alerts.txt
Suspicious ports being monitored: 23
DoS Threshold: 10 packets in 10s

Capturing packets... (Press Ctrl+C to stop)

Packet #1: 192.168.1.100 -> 8.8.8.8 | Protocol: TCP | Port: 443
Packet #2: 192.168.1.101 -> 192.168.1.1 | Protocol: UDP | Port: 53
Packet #3: 192.168.1.100 -> 8.8.8.8 | Protocol: TCP | Port: 443
Packet #4: 10.0.0.50 -> 192.168.1.1 | Protocol: TCP | Port: 22
[PORT ALERT] Suspicious port 22 detected | Source: 10.0.0.50 | Destination: 192.168.1.1 | Protocol: TCP
Packet #5: 192.168.1.105 -> 192.168.1.1 | Protocol: ICMP
Packet #6: 192.168.1.100 -> 8.8.8.8 | Protocol: TCP | Port: 443
Packet #7: 172.16.0.45 -> 192.168.1.1 | Protocol: TCP | Port: 3306
[PORT ALERT] Suspicious port 3306 detected | Source: 172.16.0.45 | Destination: 192.168.1.1 | Protocol: TCP
[DoS ALERT] Excessive packets from 192.168.1.100: 12 packets in 10s
Packet #8: 192.168.1.100 -> 8.8.8.8 | Protocol: TCP | Port: 443
...
======================================================================
IDS Summary Statistics
======================================================================
Total packets captured: 247
Unique IPs detected: 15
Alerts logged to: ids_alerts.txt

IDS stopped.
```

### Log File Output (ids_alerts.txt):
```
======================================================================
IDS Started at: 2024-01-15 14:23:45
======================================================================
[2024-01-15 14:23:47] [PORT ALERT] Suspicious port 22 detected | Source: 10.0.0.50 | Destination: 192.168.1.1 | Protocol: TCP
[2024-01-15 14:23:48] [PORT ALERT] Suspicious port 3306 detected | Source: 172.16.0.45 | Destination: 192.168.1.1 | Protocol: TCP
[2024-01-15 14:23:49] [DoS ALERT] Excessive packets from 192.168.1.100: 12 packets in 10s
[2024-01-15 14:23:50] [PORT ALERT] Suspicious port 445 detected | Source: 10.0.0.75 | Destination: 192.168.1.5 | Protocol: TCP
[2024-01-15 14:24:12] [DoS ALERT] Excessive packets from 192.168.1.100: 15 packets in 10s

======================================================================
IDS Summary Statistics
======================================================================
Total packets captured: 247
Unique IPs detected: 15
======================================================================
```

## Suspicious Ports Being Monitored

The system monitors 23 common attack ports:
- SSH (22)
- Telnet (23)
- FTP (21)
- SMTP (25)
- DNS (53)
- HTTP (80)
- HTTPS (443)
- MySQL (3306)
- PostgreSQL (5432)
- MongoDB (27017)
- Redis (6379)
- RDP (3389)
- SMB (445, 139, 135)
- And more...

## Detection Rules

### Rule 1: Excessive Packets (DoS Detection)
- **Trigger:** More than 10 packets from same IP in 10 seconds
- **Alert:** "Excessive packets from [IP]: X packets in 10s"

### Rule 2: Suspicious Ports
- **Trigger:** Packets to/from known attack ports
- **Alert:** "Suspicious port X detected | Source: A | Destination: B"

## Limitations (Beginner Version)

⚠️ This is a basic IDS for learning purposes. Real IDS systems include:
- Complex threat pattern recognition (signature-based detection)
- Machine learning models for anomaly detection
- Protocol analysis
- Payload inspection
- Geographic blocking
- Reputation databases

## Troubleshooting

| Problem | Solution |
|---------|----------|
| "Permission denied" | Run with `sudo` (Linux/Mac) or as Administrator (Windows) |
| No packets captured | Check if you're on the correct network interface |
| "No module named scapy" | Install: `pip install scapy` |
| No alerts generated | Ensure suspicious ports are being used on your network |

## Extensions (Try These!)

1. Add more detection rules based on packet size or frequency
2. Monitor for port scanning behavior
3. Create a GUI to display alerts in real-time
4. Add email notifications for critical alerts
5. Export logs to CSV format
6. Add filtering for specific IP ranges

## Educational Use

This project is perfect for learning:
- Network packet analysis
- Python security programming
- Scapy library usage
- Alert systems
- Data structures (defaultdict, set)
- Exception handling

## License

Free to use and modify for educational purposes.

---

**Note:** Always ensure you have permission to capture packets on the network you're monitoring. Unauthorized network monitoring may be illegal.
