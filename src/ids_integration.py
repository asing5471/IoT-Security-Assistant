import logging
from threading import Thread
from typing import List
from .models import Device
import syslog
from pysnmp.hlapi import *

logger = logging.getLogger("iot_assistant.ids")

# SNMP configuration (example: localhost, public community)
SNMP_TARGET = "127.0.0.1"
SNMP_PORT = 161
SNMP_COMMUNITY = "public"
SNMP_OID_BASE = "1.3.6.1.4.1.53864"  # Example enterprise OID

def send_syslog_alert(device: Device, message: str):
    """Send a syslog alert for a detected vulnerability."""
    syslog.syslog(syslog.LOG_WARNING, f"IDS Alert for {device.ip}: {message}")
    logger.info(f"Syslog alert sent for {device.ip}: {message}")

def send_snmp_trap(device: Device, message: str):
    """Send an SNMP trap alert for a detected vulnerability."""
    iterator = sendNotification(
        SnmpEngine(),
        CommunityData(SNMP_COMMUNITY, mpModel=0),
        UdpTransportTarget((SNMP_TARGET, SNMP_PORT)),
        ContextData(),
        'trap',
        NotificationType(
            ObjectIdentity(f"{SNMP_OID_BASE}.1"),
            (ObjectIdentity(f"{SNMP_OID_BASE}.2"), message),
        )
    )
    logger.info(f"SNMP trap sent for {device.ip}: {message}")

def alert_ids(device: Device, message: str):
    """
    Trigger alerts via Syslog and SNMP for high-risk vulnerabilities.
    """
    send_syslog_alert(device, message)
    try:
        send_snmp_trap(device, message)
    except Exception as e:
        logger.error(f"Failed to send SNMP trap for {device.ip}: {e}")

def monitor_devices(devices: List[Device]):
    """Monitor devices and alert IDS for critical vulnerabilities."""
    for device in devices:
        if device.vulnerabilities:
            for vuln in device.vulnerabilities:
                if "Telnet" in vuln or "admin" in vuln:
                    alert_ids(device, vuln)

def start_ids_monitor(devices: List[Device]):
    """Run IDS monitoring in a background thread."""
    thread = Thread(target=monitor_devices, args=(devices,))
    thread.daemon = True
    thread.start()
