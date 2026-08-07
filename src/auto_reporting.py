import smtplib
from email.mime.text import MIMEText
from typing import List
from .models import Device

SMTP_SERVER = "smtp.example.com"
SMTP_PORT = 587
SMTP_USER = "alerts@example.com"
SMTP_PASSWORD = "YOUR_PASSWORD"
ALERT_RECIPIENTS = ["security@example.com"]

def send_email_alert(subject: str, body: str, recipients=ALERT_RECIPIENTS):
    """Send an email alert for critical vulnerabilities."""
    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = SMTP_USER
    msg["To"] = ", ".join(recipients)

    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()
        server.login(SMTP_USER, SMTP_PASSWORD)
        server.sendmail(SMTP_USER, recipients, msg.as_string())

def report_vulnerabilities(devices: List[Device]):
    """Generate automated reports for all detected vulnerabilities."""
    for device in devices:
        if device.vulnerabilities:
            body = f"Device {device.ip} has the following vulnerabilities:\n" + "\n".join(device.vulnerabilities)
            send_email_alert(f"Vulnerability Alert: {device.ip}", body)
