import tkinter as tk
from tkinter import ttk
from .scanner import discover_devices, scan_ports
from .assessor import assess_device
from .config import DASHBOARD_REFRESH_INTERVAL

class IoTSecurityDashboard:
    """Tkinter-based dashboard to monitor IoT devices and vulnerabilities."""

    def __init__(self, root, network="192.168.1.0/24"):
        self.root = root
        self.root.title("IoT Security Assistant")
        self.network = network

        self.tree = ttk.Treeview(root, columns=("IP", "MAC", "Vulnerabilities"), show="headings")
        for col in ("IP", "MAC", "Vulnerabilities"):
            self.tree.heading(col, text=col)
        self.tree.pack(fill="both", expand=True)

        self.refresh_data()

    def refresh_data(self):
        """Refresh network scan and vulnerability data periodically."""
        self.tree.delete(*self.tree.get_children())

        devices = discover_devices(self.network)
        scan_ports(devices)
        for device in devices:
            assess_device(device)
            vulns = ", ".join(device.vulnerabilities) if device.vulnerabilities else "None"
            self.tree.insert("", "end", values=(device.ip, device.mac, vulns))

        self.root.after(DASHBOARD_REFRESH_INTERVAL, self.refresh_data)

if __name__ == "__main__":
    root = tk.Tk()
    app = IoTSecurityDashboard(root)
    root.mainloop()
