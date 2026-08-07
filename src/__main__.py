import tkinter as tk
from src.dashboard import IoTSecurityDashboard
from src.api_server import run_server as run_api_server
from src.secure_dashboard import app as secure_app
from src.ids_integration import start_ids_monitor
from src.scanner import discover_devices, scan_ports

# Launch REST API in background thread
run_api_server()

# Launch secure web dashboard in background thread
from threading import Thread
secure_thread = Thread(target=lambda: secure_app.run(host="0.0.0.0", port=8000, use_reloader=False))
secure_thread.daemon = True
secure_thread.start()

# Launch IDS monitor in background thread (using latest network scan)
devices = discover_devices("192.168.1.0/24")
scan_ports(devices)
start_ids_monitor(devices)

# Launch Tkinter dashboard GUI
root = tk.Tk()
app = IoTSecurityDashboard(root)
root.mainloop()
