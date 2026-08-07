# IoT Security Assistant — Architecture Overview

---

## 1. Core Architecture

The IoT Security Assistant is designed around four primary layers:

1. **Network Discovery Layer**  
   Detects devices via ARP scanning (`scapy`) and enumerates open ports (`python-nmap`).

2. **Vulnerability Assessment Layer**  
   Evaluates devices for known weaknesses (Telnet, exposed HTTP portals, default credentials).

3. **Interface Layer**  
   - **Tkinter Dashboard:** GUI showing devices, vulnerabilities, and patch recommendations, synchronized with web dashboard.  
   - **Flask REST API:** JSON-based endpoints for remote access.  
   - **Secure Web Dashboard:** Flask-based web interface with session-based authentication, RBAC, multi-role support, and activity analytics.

4. **Security Enforcement Layer**  
   - **Patch Recommendations:** Automated guidance including static and CVE database-driven remediation.  
   - **IDS & SIEM Integration:** Monitors devices, logs high-risk vulnerabilities, sends syslog/SNMP alerts, and forwards alerts to external SIEM systems with correlation.  
   - **Automated Vulnerability Reporting:** Scheduled scans with email alerts for detected vulnerabilities.

---

## 2. Data Flow

Network Scan → Port Detection → Vulnerability Assessment → Patch Recommendations (Static & CVE) →  
IDS/SIEM Alerts → Automated Reporting → Dashboard/API/Web Interface

1. `scanner.py` discovers devices and open ports.  
2. `assessor.py` evaluates vulnerabilities.  
3. `patch_recommendations.py` + `cve_patch_recommendations.py` suggest remediation.  
4. `ids_integration.py` + `siem_integration.py` trigger correlated alerts for critical vulnerabilities.  
5. `auto_reporting.py` sends scheduled email alerts.  
6. Data is presented through:
   - Tkinter dashboard (`dashboard.py`)  
   - REST API (`api_server.py`)  
   - Secure web dashboard with session authentication and RBAC (`secure_web_dashboard.py`)

---

## 3. Key Modules

| Module | Responsibility |
|--------|----------------|
| `scanner.py` | Device discovery & port scanning |
| `assessor.py` | Device vulnerability assessment |
| `patch_recommendations.py` | Automated remediation guidance (static) |
| `cve_patch_recommendations.py` | CVE-driven patch recommendations |
| `ids_integration.py` | IDS monitoring with syslog and SNMP |
| `siem_integration.py` | External SIEM alert forwarding and correlation |
| `auto_reporting.py` | Scheduled automated email vulnerability reporting |
| `dashboard.py` | Tkinter GUI visualization |
| `api_server.py` | REST API for programmatic access |
| `secure_web_dashboard.py` | Session-based web dashboard with RBAC and multi-role support |
| `shared_store.py` | Synchronization between GUI and web dashboard |
| `logger_setup.py` | Centralized logging configuration |
| `models.py` | Device data structures |
| `config.py` | Configuration constants |
| `utils.py` | Networking utility functions |

---

## 4. Security & Extensibility

- Centralized logging via `logger_setup.py`.  
- Role-based access control and session authentication for sensitive endpoints.  
- Modular design enables:
  - Static and CVE-driven patch recommendations  
  - Integration with external IDS/SIEM systems with alert correlation  
  - Hybrid GUI and web-based visualization  
  - Scheduled automated alerts and reporting  
  - Multi-role management and session analytics  

---
