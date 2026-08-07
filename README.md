# IoT Security Assistant

Python-based IoT security framework for smart home device scanning, vulnerability detection, and live dashboard monitoring.

---

## Overview

The **IoT Security Assistant** is a modular framework designed to enhance the security of smart home environments.  
It provides device discovery, vulnerability detection, CVE-driven patch recommendations, and live visualization through a Tkinter dashboard, REST API, and secure web dashboard.

---

## Features

- **Network Scanning** – Uses `scapy` and `python-nmap` for reliable device discovery and open port enumeration.  
- **Vulnerability Assessment** – Detects insecure services, exposed interfaces, and potential misconfigurations.  
- **Patch Recommendations** – Static and CVE-driven recommendations to remediate detected vulnerabilities.  
- **Dashboard Interface** – Real-time Tkinter GUI with device listings, vulnerabilities, and auto-refresh.  
- **Secure Web Dashboard** – Flask-based web dashboard with session-based authentication, RBAC, multi-role support, and activity analytics.  
- **REST API** – JSON endpoints for triggering scans and retrieving device data.  
- **IDS & SIEM Integration** – Sends alerts via syslog, SNMP, and external SIEM for high-risk vulnerabilities, with correlation support.  
- **Automated Reporting** – Email alerts for detected vulnerabilities and scheduled reporting.  
- **Hybrid GUI + Web Sync** – Shared store ensures Tkinter and web dashboard display consistent data.  
- **Extensible Architecture** – Modular code ready for CLI, additional APIs, or external integration.  
- **Cross-Platform** – Compatible with macOS, Linux, and Windows environments.

---

## Installation

```bash
git clone https://github.com/sokolov980/iot-security-assistant.git
cd iot-security-assistant
pip install -r requirements/base.txt
```

---

## Usage

### Run the Tkinter Dashboard

```bash
python -m src
```

Displays live IoT scan results, vulnerabilities, and patch recommendations, synchronized with the web dashboard.

---

## Run the REST API

```bash
python -m src.api_server
```

#### Available Endpoints

| Method | Endpoint | Description |
|--------|---------|-------------|
| GET    | /api/scan?network=192.168.1.0/24 | Perform a full device discovery and vulnerability scan |
| GET    | /api/devices | Retrieve last scan results in JSON format |

---

## Run Secure Web Dashboard with RBAC

```bash
python -m src.secure_dashboard
```

#### RBAC Protected Endpoints

| Method | Endpoint | Role  | Description |
|--------|---------|-------|-------------|
| GET    | /secure/scan   | admin  | Perform full scan and assessment |
| GET    | /secure/devices | viewer | Retrieve last scan results (viewer access) |

Login via POST `/login` with JSON:

```bash
curl -X POST http://127.0.0.1:8000/login \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "adminpass"}'
```

---

## CVE Feed Updates

```bash
python -m src.cve_feed_updater
```

Fetches the latest CVEs and updates the local CVE database for patch recommendations.

---

## CVE-Based Patch Recommendations

```python
from src.cve_patch_recommendations import recommend_cve_patches
from src.models import Device

device = Device(ip="192.168.1.10", mac="AA:BB:CC:DD:EE:FF", vendor="Unknown",
                open_ports=[23,80], vulnerabilities=["Telnet port open (unsecured access)"])
recommendations = recommend_cve_patches(device)
print(recommendations)
```

---

## IDS & SIEM Integration

```python
from src.siem_integration import monitor_siem

monitor_siem(devices)
```

Sends correlated alerts via syslog, SNMP, and external SIEM for critical vulnerabilities.

---

## Hybrid GUI + Web Sync

Tkinter GUI and web dashboard share device data via:

```python
from src.shared_store import save_devices, load_devices

save_devices(devices)  # Save scan results
shared_data = load_devices()  # Load for web dashboard or GUI
```

---

## Automated & Scheduled Vulnerability Reporting

```python
python -m src.scheduled_reporting
```

Schedules daily scans and sends email alerts for detected vulnerabilities using `auto_reporting.py`.

---

## Logging

All modules log to `logs/iot_assistant.log` with `INFO` verbosity.

Both console and file logging are configured in `logger_setup.py`.

---

## Development

### Lint and Format

```bash
flake8 src/
black src/
```

### Run Tests

```bash
pytest tests/
```

---
