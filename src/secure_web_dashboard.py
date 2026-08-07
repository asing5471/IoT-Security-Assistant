from flask import Flask, session, request, jsonify, redirect, url_for
from functools import wraps
from .scanner import discover_devices, scan_ports
from .assessor import assess_device
import sqlite3
from pathlib import Path

app = Flask(__name__)
app.secret_key = "YOUR_SECURE_RANDOM_KEY"

DB_PATH = Path("data/user_activity.db")
DB_PATH.parent.mkdir(exist_ok=True)

USERS = {
    "admin": {"password": "adminpass", "role": "admin"},
    "viewer": {"password": "viewerpass", "role": "viewer"},
    "auditor": {"password": "auditpass", "role": "auditor"},
}

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS activity_log (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        username TEXT,
                        action TEXT,
                        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                     )""")
    conn.commit()
    conn.close()

init_db()

def log_user_activity(username, action):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO activity_log (username, action) VALUES (?, ?)", (username, action))
    conn.commit()
    conn.close()

def login_required(role="viewer"):
    """Decorator for RBAC-protected routes."""
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            if not session.get("username"):
                return redirect(url_for("login"))
            user_role = USERS[session["username"]]["role"]
            if role == "admin" and user_role != "admin":
                return jsonify({"error": "Forbidden"}), 403
            return f(*args, **kwargs)
        return wrapper
    return decorator

@app.route("/login", methods=["POST"])
def login():
    data = request.json
    username = data.get("username")
    password = data.get("password")
    user = USERS.get(username)
    if user and user["password"] == password:
        session["username"] = username
        log_user_activity(username, "Logged in")
        return jsonify({"message": "Logged in successfully"})
    return jsonify({"error": "Invalid credentials"}), 401

@app.route("/logout")
def logout():
    if "username" in session:
        log_user_activity(session["username"], "Logged out")
    session.clear()
    return jsonify({"message": "Logged out"})

@app.route("/web/scan")
@login_required(role="admin")
def web_scan():
    network = request.args.get("network", "192.168.1.0/24")
    devices = discover_devices(network)
    scan_ports(devices)
    for device in devices:
        assess_device(device)
    log_user_activity(session["username"], f"Performed scan on {network}")
    return jsonify([device.__dict__ for device in devices])

@app.route("/web/devices")
@login_required(role="viewer")
def web_devices():
    log_user_activity(session["username"], "Viewed device scan results")
    return jsonify({"message": "Return cached scan results here"})
