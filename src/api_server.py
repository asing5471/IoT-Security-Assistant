from flask import Flask, jsonify, request
from threading import Thread
from .scanner import discover_devices, scan_ports
from .assessor import assess_device
from .logger_setup import setup_logger

logger = setup_logger()
app = Flask(__name__)

# In-memory cache for last scan results
scan_results = []

@app.route("/api/scan", methods=["GET"])
def perform_scan():
    """Endpoint to trigger a full network scan and vulnerability assessment."""
    network = request.args.get("network", "192.168.1.0/24")
    logger.info(f"API triggered scan for network: {network}")

    devices = discover_devices(network)
    scan_ports(devices)

    for device in devices:
        assess_device(device)

    global scan_results
    scan_results = [device.__dict__ for device in devices]

    return jsonify({"status": "success", "devices": scan_results})

@app.route("/api/devices", methods=["GET"])
def get_devices():
    """Return last known scan results."""
    return jsonify(scan_results)

def run_server(host="0.0.0.0", port=5000):
    """Run the API server in a separate thread."""
    thread = Thread(target=app.run, kwargs={"host": host, "port": port, "use_reloader": False})
    thread.daemon = True
    thread.start()
    logger.info(f"API server running at http://{host}:{port}")

if __name__ == "__main__":
    run_server()
