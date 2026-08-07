import requests
from bs4 import BeautifulSoup
from .logger_setup import setup_logger

logger = setup_logger()

COMMON_VULNS = {
    23: "Telnet port open (unsecured access)",
    80: "Unsecured HTTP interface",
    8080: "Potential admin interface",
}

def assess_device(device):
    """Assess a single device for basic vulnerabilities."""
    vulns = []

    for port in device.open_ports:
        if port in COMMON_VULNS:
            vulns.append(COMMON_VULNS[port])

    try:
        if 80 in device.open_ports:
            resp = requests.get(f"http://{device.ip}", timeout=2)
            soup = BeautifulSoup(resp.text, "html.parser")
            title = soup.title.string if soup.title else "Unknown"
            if "login" in title.lower():
                vulns.append("Exposed web login portal")
    except Exception:
        pass

    device.vulnerabilities = vulns
    logger.info(f"{device.ip} vulnerabilities: {vulns}")
