import nmap
from scapy.all import ARP, Ether, srp
from .models import Device
from .config import SCAN_PORTS, SCAN_TIMEOUT
from .logger_setup import setup_logger

logger = setup_logger()

def discover_devices(network: str):
    """Use ARP scanning to discover active devices on the network."""
    logger.info(f"Scanning network: {network}")
    arp = ARP(pdst=network)
    ether = Ether(dst="ff:ff:ff:ff:ff:ff")
    result = srp(ether / arp, timeout=SCAN_TIMEOUT, verbose=False)[0]

    devices = []
    for _, received in result:
        device = Device(
            ip=received.psrc,
            mac=received.hwsrc,
            vendor="Unknown",
            open_ports=[],
        )
        devices.append(device)
        logger.info(f"Discovered device: {device.ip} ({device.mac})")
    return devices


def scan_ports(devices):
    """Use nmap to scan known ports on discovered devices."""
    nm = nmap.PortScanner()
    for device in devices:
        try:
            nm.scan(device.ip, arguments=f"-p {','.join(map(str, SCAN_PORTS))}")
            open_ports = [
                port for port, data in nm[device.ip]['tcp'].items()
                if data['state'] == 'open'
            ]
            device.open_ports = open_ports
            logger.info(f"{device.ip} open ports: {open_ports}")
        except Exception as e:
            logger.error(f"Error scanning {device.ip}: {e}")
