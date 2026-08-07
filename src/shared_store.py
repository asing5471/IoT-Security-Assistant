import json
from pathlib import Path

STORE_FILE = Path("data/shared_devices.json")
STORE_FILE.parent.mkdir(exist_ok=True)

def save_devices(devices):
    """Save device list to shared store for GUI/web synchronization."""
    with STORE_FILE.open("w") as f:
        json.dump([d.__dict__ for d in devices], f, indent=2)

def load_devices():
    """Load device list from shared store."""
    if STORE_FILE.exists():
        with STORE_FILE.open() as f:
            return json.load(f)
    return []
