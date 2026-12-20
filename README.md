Network Intrusion Detection System (NIDS)

Project Overview

This project is a Network Intrusion Detection System developed using Suricata and Python.

It analyzes network traffic from PCAP files and detects suspicious network activities using custom detection rules.

Features

- SSH Connection Detection
- HTTP Traffic Detection
- ICMP Ping Detection
- Network Event Logging
- Security Alert Reports
- Incident Response Reports
- Security Dashboard
- Automatic Response Simulation

Technologies Used

- Suricata 7.0.8
- Python 3
- HTML
- CSS
- JavaScript
- Chart.js
- Android Terminal

Detection Results

The system successfully detected three types of network activities:

1. SSH Connection Attempt
2. HTTP Traffic
3. ICMP Ping

Verification Test:

- Total Events: 7
- Total Alerts: 3

Project Structure

- dashboard/ – Security dashboard
- documentation/ – Project documentation and PDF report
- logs/ – Suricata logs
- rules/ – Custom detection rules
- verification-logs/ – Verification test logs

Limitations

- Testing was performed using offline PCAP analysis.
- Live network monitoring was not available due to Android permission restrictions.
- Actual IP blocking was not implemented. Response actions were simulated.

Conclusion

The project demonstrates network intrusion detection using Suricata, custom rules, Python-based reporting, and a security dashboard.

Author

Jagruti Shelar
