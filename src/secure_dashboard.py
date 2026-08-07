from flask import Flask, request, jsonify, abort
from functools import wraps
from .scanner import discover_devices, scan_ports
from .assessor import assess_device

app = Flask(__name__)

# Simple user database for RBAC
USERS = {
    "admin": {"password": "adminpass", "role": "admin"},
    "viewer": {"password": "viewerpass", "role": "viewer"}
}

def check_auth(username, password):
    user = USERS.get(username)
    return user and user["password"] == password

def requires_auth(role="viewer"):
    """Decorator to enforce role-based access control."""
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            auth = request.authorization
            if not auth or not check_auth(auth.username, auth.password):
                return abort(401)
            if USERS[auth.username]["role"] != role and role == "admin":
                return abort(403)
            return f(*args, **kwargs)
        return wrapper
    return decorator

@app.route("/secure/scan", methods=["GET"])
@requires_auth(role="admin")
def secure_scan():
    network = request.args.get("network", "192.168.1.0/24")
    devices = discover_devices(network)
    scan_ports(devices)
    for device in devices:
        assess_device(device)
    return jsonify([device.__dict__ for device in devices])

@app.route("/secure/devices", methods=["GET"])
@requires_auth(role="viewer")
def secure_devices():
    """Return last scan results for authorized users."""
    return jsonify({"message": "Endpoint ready for integration with device cache."})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
