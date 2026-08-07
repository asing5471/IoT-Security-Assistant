import requests
from typing import List
from .models import Device
from .ids_integration import alert_ids
import logging

logger = logging.getLogger("iot_assistant.siem")

SIEM_ENDPOINT = "http://siem.example.com/api/alerts"
SIEM_API_KEY = "YOUR_API_KEY"

def send_siem_alert(device: Device, message: str):
    """Send vulnerability alert to external SIEM."""
    payload = {"device_ip": device.ip, "mac": device.mac, "vulnerability": message}
    headers = {"Authorization": f"Bearer {SIEM_API_KEY}"}
    try:
        response = requests.post(SIEM_ENDPOINT, json=payload, headers=headers, timeout=3)
        if response.status_code == 200:
            logger.info(f"SIEM alert sent for {device.ip}")
        else:
            logger.error(f"SIEM alert failed for {device.ip}: {response.status_code}")
    except Exception as e:
        logger.error(f"Error sending SIEM alert for {device.ip}: {e}")

def correlate_alerts(devices: List[Device]):
    """
    Aggregate device alerts and flag critical multi-device risks.
    Devices with multiple vulnerabilities or repeated alerts are prioritized.
    """
    critical_devices = []
    for device in devices:
        if device.vulnerabilities and len(device.vulnerabilities) > 2:
            critical_devices.append(device)
    return critical_devices

def monitor_siem(devices: List[Device]):
    """Send alerts and perform correlation for all devices."""
    critical_devices = correlate_alerts(devices)
    for device in critical_devices:
        for vuln in device.vulnerabilities:
            alert_ids(device, vuln)
            send_siem_alert(device, vuln)
