"""
Network IDS Frontend using Streamlit
Real-time monitoring dashboard for the IDS system
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import time
import json
from collections import defaultdict
import os

# Page configuration
st.set_page_config(
    page_title="Network IDS Dashboard",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main {
        padding-top: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    .alert-critical {
        background-color: #ffcccc;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #ff0000;
    }
    .alert-warning {
        background-color: #ffe6cc;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #ff9900;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'alerts' not in st.session_state:
    st.session_state.alerts = []
if 'packets' not in st.session_state:
    st.session_state.packets = []
if 'ip_stats' not in st.session_state:
    st.session_state.ip_stats = defaultdict(int)


def read_log_file():
    """Read and parse the IDS log file"""
    log_file = "ids_alerts.txt"
    alerts = []
    
    if os.path.exists(log_file):
        try:
            with open(log_file, "r") as f:
                lines = f.readlines()
                for line in lines:
                    line = line.strip()
                    if line and "[" in line and "]" in line:
                        # Parse alert lines
                        if "[ALERT]" in line or "[DoS ALERT]" in line or "[PORT ALERT]" in line:
                            alerts.append(line)
        except Exception as e:
            st.error(f"Error reading log file: {e}")
    
    return alerts


def parse_alerts(alerts):
    """Parse alerts into structured data"""
    parsed = {
        'dos_alerts': [],
        'port_alerts': [],
        'total_alerts': len(alerts)
    }
    
    for alert in alerts:
        if 'DoS ALERT' in alert:
            parsed['dos_alerts'].append(alert)
        elif 'PORT ALERT' in alert:
            parsed['port_alerts'].append(alert)
    
    return parsed


def get_dashboard_stats():
    """Calculate statistics for the dashboard"""
    alerts = read_log_file()
    parsed = parse_alerts(alerts)
    
    stats = {
        'total_alerts': parsed['total_alerts'],
        'dos_attacks': len(parsed['dos_alerts']),
        'port_scans': len(parsed['port_alerts']),
        'recent_alerts': alerts[-5:] if alerts else []
    }
    
    return stats


# Header
col1, col2, col3 = st.columns([1, 3, 1])
# with col1:
#     # st.image("", width=100)
with col2:
    st.title("🛡️ Network Intrusion Detection System")
    st.markdown("### Real-time Monitoring Dashboard")
with col3:
    st.write("")

# Add divider
st.divider()

# Sidebar
with st.sidebar:
    st.header("⚙️ Configuration")
    
    refresh_rate = st.slider(
        "Refresh Rate (seconds)",
        min_value=1,
        max_value=30,
        value=5
    )
    
    st.divider()
    
    # System Status
    st.subheader("System Status")
    col1, col2 = st.columns(2)
    with col1:
        if os.path.exists("ids_alerts.txt"):
            st.success("✓ Log File Active")
        else:
            st.warning("⚠ No Log File")
    with col2:
        st.info(f"Updated: {datetime.now().strftime('%H:%M:%S')}")
    
    st.divider()
    
    # About
    st.subheader("About IDS")
    st.info("""
    This is a beginner-friendly Network Intrusion Detection System.
    
    **Features:**
    - Packet capture & analysis
    - DoS attack detection
    - Suspicious port monitoring
    - Real-time alerts
    - Log persistence
    """)


# Main dashboard
stats = get_dashboard_stats()

# Key Metrics Row
st.subheader("📊 Key Metrics")
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="Total Alerts",
        value=stats['total_alerts'],
        delta=None,
        delta_color="inverse"
    )

with col2:
    st.metric(
        label="DoS Attacks",
        value=stats['dos_attacks'],
        delta=None,
        delta_color="inverse"
    )

with col3:
    st.metric(
        label="Port Scans",
        value=stats['port_scans'],
        delta=None,
        delta_color="inverse"
    )

with col4:
    st.metric(
        label="System Status",
        value="ACTIVE" if stats['total_alerts'] > 0 else "IDLE",
        delta=None
    )

st.divider()

# Alert Summary
st.subheader("🚨 Alert Summary")

col1, col2 = st.columns(2)

with col1:
    st.write("### Alert Type Distribution")
    alert_data = pd.DataFrame({
        'Type': ['DoS Attacks', 'Port Scans'],
        'Count': [stats['dos_attacks'], stats['port_scans']]
    })
    
    if alert_data['Count'].sum() > 0:
        fig = px.pie(
            alert_data,
            values='Count',
            names='Type',
            color=['#FF6B6B', '#FFA500'],
            hole=0.4
        )
        fig.update_traces(textposition='inside', textinfo='percent+label')
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No alerts detected yet")

with col2:
    st.write("### Alert Status")
    if stats['total_alerts'] > 0:
        st.success(f"✓ {stats['total_alerts']} Total Alerts Detected")
        st.warning(f"⚠ {stats['dos_attacks']} DoS Attacks")
        st.error(f"🔴 {stats['port_scans']} Suspicious Port Attempts")
    else:
        st.success("✓ No threats detected - System clean!")

st.divider()

# Recent Alerts
st.subheader("📋 Recent Alerts")

if stats['recent_alerts']:
    for idx, alert in enumerate(stats['recent_alerts'], 1):
        if 'DoS ALERT' in alert:
            st.markdown(f"""
            <div class='alert-critical'>
            <strong>🔴 DoS Alert #{idx}</strong><br>
            {alert}
            </div>
            """, unsafe_allow_html=True)
        elif 'PORT ALERT' in alert:
            st.markdown(f"""
            <div class='alert-warning'>
            <strong>⚠️ Port Alert #{idx}</strong><br>
            {alert}
            </div>
            """, unsafe_allow_html=True)
        else:
            st.info(f"{alert}")
else:
    st.success("✓ No recent alerts - Network is clean!")

st.divider()

# Detailed Alerts Tab
st.subheader("📑 All Alerts")

alerts = read_log_file()

if alerts:
    # Create expandable sections for each alert
    with st.expander(f"View All {len(alerts)} Alerts", expanded=False):
        st.write(f"**Total Alerts: {len(alerts)}**")
        
        # Create a DataFrame for better visualization
        alert_list = []
        for alert in alerts:
            if "[" in alert and "]" in alert:
                alert_list.append({"Alert": alert})
        
        if alert_list:
            df_alerts = pd.DataFrame(alert_list)
            st.dataframe(df_alerts, use_container_width=True, hide_index=True)
        
        # Download option
        col1, col2 = st.columns(2)
        with col1:
            alert_text = "\n".join(alerts)
            st.download_button(
                label="📥 Download All Alerts",
                data=alert_text,
                file_name=f"ids_alerts_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                mime="text/plain"
            )
        
        with col2:
            if st.button("🗑️ Clear Alert Log"):
                try:
                    with open("ids_alerts.txt", "w") as f:
                        f.write(f"IDS Alerts Reset at: {datetime.now()}\n")
                    st.success("Alert log cleared!")
                    st.rerun()
                except Exception as e:
                    st.error(f"Error clearing log: {e}")
else:
    st.info("No alerts found in log file")

st.divider()

# Statistics and Charts
st.subheader("📈 Statistics")

col1, col2 = st.columns(2)

with col1:
    st.write("### Detection Rules Configuration")
    st.info("""
    **Rule 1: DoS Detection**
    - Threshold: 10 packets
    - Time Window: 10 seconds
    - Trigger: Excessive packets from same IP
    
    **Rule 2: Port Detection**
    - Monitoring: 23 suspicious ports
    - Ports Include: SSH (22), SMB (445), MySQL (3306), etc.
    - Trigger: Traffic on known attack ports
    """)

with col2:
    st.write("### System Information")
    col_a, col_b = st.columns(2)
    with col_a:
        st.write("**Log File:**")
        if os.path.exists("ids_alerts.txt"):
            file_size = os.path.getsize("ids_alerts.txt") / 1024
            st.write(f"📄 {file_size:.2f} KB")
        else:
            st.write("Not created yet")
    
    with col_b:
        st.write("**Last Updated:**")
        st.write(f"🕐 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

st.divider()

# Help Section
with st.expander("❓ Help & Information"):
    st.write("""
    ### How to use this Dashboard
    
    1. **Metrics Section**: Shows real-time attack statistics
    2. **Alert Summary**: Displays alert distribution
    3. **Recent Alerts**: Shows last 5 detected threats
    4. **All Alerts**: View and download complete alert history
    5. **Statistics**: System configuration and status info
    
    ### Alert Types
    - **🔴 DoS Alerts**: Excessive packets from same source IP
    - **⚠️ Port Alerts**: Traffic on suspicious ports
    
    ### Quick Tips
    - Refresh rate can be adjusted in the sidebar
    - Alerts are automatically logged to `ids_alerts.txt`
    - Download alerts for analysis and reporting
    - Clear logs if needed for fresh monitoring
    
    ### Suspicious Ports Monitored
    SSH (22), Telnet (23), FTP (21), SMTP (25), DNS (53),
    SMB (445, 139, 135), MySQL (3306), PostgreSQL (5432),
    MongoDB (27017), Redis (6379), RDP (3389), and more...
    """)

# Auto-refresh
time.sleep(refresh_rate)
st.rerun()
