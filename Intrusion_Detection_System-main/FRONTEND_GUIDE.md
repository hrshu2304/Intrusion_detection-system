# Network IDS - Streamlit Frontend Guide

## 🎨 Dashboard Features

The Streamlit frontend provides a modern, real-time monitoring dashboard for the Network IDS system.

### Dashboard Components

1. **Key Metrics Section**
   - Total Alerts Count
   - DoS Attacks Detected
   - Port Scans Detected
   - System Status

2. **Alert Summary**
   - Pie chart showing DoS vs Port alert distribution
   - Alert status indicators
   - Real-time threat assessment

3. **Recent Alerts Display**
   - Last 5 alerts with color coding
   - DoS attacks shown in red
   - Port alerts shown in orange
   - Severity indicators

4. **Detailed Alert Viewer**
   - View all alerts in expandable section
   - Download alerts as text file
   - Clear alert log functionality
   - Timestamped alert records

5. **Statistics Section**
   - Detection rules configuration display
   - System information and status
   - File size and last update time

6. **Auto-refresh**
   - Configurable refresh rate (1-30 seconds)
   - Real-time updates from IDS log file

## 📦 Installation

### Step 1: Install Dependencies

```bash
pip install streamlit plotly pandas
```

### Step 2: Verify Installation

```bash
streamlit --version
```

## 🚀 Usage

### Option A: Run Backend + Frontend Together (Recommended)

```bash
# Windows (as Administrator)
python run_full_ids.py

# Linux/Mac (with sudo)
sudo python3 run_full_ids.py
```

This will:
- Start the IDS backend (packet capture)
- Automatically open the Streamlit dashboard
- Connect them automatically

### Option B: Run Backend and Frontend Separately

**Terminal 1 - Start Backend:**
```bash
# Windows (as Administrator)
python ids_system.py

# Linux/Mac (with sudo)
sudo python3 ids_system.py
```

**Terminal 2 - Start Frontend:**
```bash
streamlit run ids_frontend.py
```

The dashboard will open automatically at `http://localhost:8501`

### Option C: Run Only Frontend (View existing logs)

If IDS is already running:
```bash
streamlit run ids_frontend.py
```

## 🎯 Dashboard Interface

### Sidebar Controls

- **Refresh Rate Slider**: Adjust how often the dashboard updates (1-30 seconds)
- **System Status**: Shows if log file is active
- **About IDS**: Quick information about the system
- **Update Timestamp**: Shows last dashboard refresh time

### Main Dashboard Sections

#### 1. Key Metrics (4 Cards)
```
┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│Total Alerts  │  │ DoS Attacks  │  │Port Scans    │  │System Status │
│      5       │  │      2       │  │      3       │  │    ACTIVE    │
└──────────────┘  └──────────────┘  └──────────────┘  └──────────────┘
```

#### 2. Alert Summary
- Pie chart with alert distribution
- Color-coded by alert type
- Percentage breakdowns

#### 3. Recent Alerts (Last 5)
```
🔴 DoS Alert #1
[2024-01-15 14:23:47] [DoS ALERT] Excessive packets from 192.168.1.100: 12 packets in 10s

⚠️ Port Alert #2
[2024-01-15 14:23:48] [PORT ALERT] Suspicious port 22 detected | Source: 10.0.0.50 | Destination: 192.168.1.1 | Protocol: TCP
```

#### 4. All Alerts Viewer
- Expandable section showing all alerts
- Table format for easy reading
- Download button for export
- Clear log button

## 📊 Sample Dashboard Output

### When No Threats Detected
```
✓ No threats detected - System clean!
```

### When Alerts Present
```
Total Alerts: 5
DoS Attacks: 2
Port Scans: 3
System Status: ACTIVE

Alert Distribution:
- DoS Attacks: 40%
- Port Scans: 60%
```

## 🔧 Configuration

### Adjust Refresh Rate

In the sidebar, use the slider to set refresh rate:
- **1 second**: Real-time updates (more CPU usage)
- **5 seconds**: Balanced (default)
- **30 seconds**: Light monitoring

### Download Alerts

Click the "📥 Download All Alerts" button to get a text file of all alerts.

### Clear Logs

Click "🗑️ Clear Alert Log" to reset all alerts (useful for testing fresh monitoring).

## 📈 Understanding the Metrics

### Total Alerts
Sum of all DoS and Port scan alerts detected since monitoring started.

### DoS Attacks
Number of times the system detected excessive packets from the same source IP.

### Port Scans
Number of times traffic was detected on suspicious ports.

### System Status
- **ACTIVE**: At least 1 alert has been detected
- **IDLE**: No alerts detected yet

## 🎨 Dashboard Color Scheme

| Element | Color | Meaning |
|---------|-------|---------|
| DoS Alert | Red (#FF6B6B) | Critical threat |
| Port Alert | Orange (#FFA500) | Warning threat |
| Success | Green | System safe |
| Info | Blue | General information |

## 📱 Browser Compatibility

Works on:
- ✓ Chrome/Chromium
- ✓ Firefox
- ✓ Safari
- ✓ Edge
- ✓ Any modern browser

## 🐛 Troubleshooting

### Dashboard not updating
- Check if IDS backend is running
- Verify `ids_alerts.txt` exists
- Try increasing refresh rate

### Streamlit won't start
```bash
pip install --upgrade streamlit
streamlit run ids_frontend.py
```

### No alerts showing
- IDS might not have captured any threats
- Check that suspicious ports/IPs are on your network
- Verify log file permissions

### "Port 8501 already in use"
```bash
streamlit run ids_frontend.py --server.port 8502
```

## ⚡ Performance Tips

1. **For slower systems**:
   - Increase refresh rate to 15-30 seconds
   - Clear alert log periodically
   - Monitor on a different machine

2. **For real-time monitoring**:
   - Use 1-3 second refresh rate
   - Run on modern hardware
   - Minimize other applications

## 🔒 Security Notes

- Dashboard listens on `localhost:8501` by default (local network only)
- To expose externally (not recommended):
  ```bash
  streamlit run ids_frontend.py --server.address 0.0.0.0
  ```

- Always run IDS on a secure, monitored network

## 📊 Data Storage

- All data read from: `ids_alerts.txt`
- No database required
- File-based logging for portability
- Alerts include timestamps and details

## 🚀 Next Steps

After setting up the frontend:

1. Monitor your network for attacks
2. Study the alerts generated
3. Customize detection rules
4. Add email notifications
5. Create performance reports

## 📝 Example Workflow

```
1. Start: python run_full_ids.py
2. Open: http://localhost:8501 (auto-opens)
3. Monitor: Watch alerts appear in real-time
4. Analyze: Review alert patterns
5. Export: Download alerts for analysis
6. Stop: Press Ctrl+C to stop both processes
```

## 🎓 Learning Outcomes

- Real-time data visualization with Streamlit
- Dashboard design principles
- Multi-process Python applications
- Alert system UI/UX
- Data visualization with Plotly

---

For IDS backend details, see [README.md](README.md) and [TESTING_GUIDE.md](TESTING_GUIDE.md)
