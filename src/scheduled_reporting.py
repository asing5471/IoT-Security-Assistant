import schedule
import time
from src.auto_reporting import report_vulnerabilities
from src.scanner import discover_devices, scan_ports

def job():
    devices = discover_devices("192.168.1.0/24")
    scan_ports(devices)
    report_vulnerabilities(devices)

# Schedule daily report at 8:00 AM
schedule.every().day.at("08:00").do(job)

print("Scheduled automated reporting running...")

while True:
    schedule.run_pending()
    time.sleep(60)
