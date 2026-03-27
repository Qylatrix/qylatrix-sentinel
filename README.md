# Qylatrix Sentinel - Lightweight File Integrity and Anomaly Monitoring System

Sentinel is a proactive security tool designed to monitor critical directories for unauthorized changes. It builds a baseline of file hashes and alerts you in real-time if a modification, deletion, or addition is detected.

## Features
- SHA-256 Verification: Cryptographic integrity checking for all monitored files.
- Recursive Monitoring: Watches entire directory trees for anomalous activity.
- Real-time Alerts: Instant terminal updates when a change is detected.
- Low Footprint: Optimized for edge deployment and long-running sentinel processes.

## Usage
```bash
# Start monitoring the current directory
python sentinel.py

# Monitor a specific target directory
python sentinel.py /var/www/html
```

---
*Part of the Qylatrix Security Suite | Created by Pretam Saha*
