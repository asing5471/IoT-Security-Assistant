import requests
import json
from datetime import datetime
from pathlib import Path

CVE_FEED_URL = "https://cve.circl.lu/api/last"  # Latest CVEs
LOCAL_DB = Path("data/cve_feed.json")

def update_cve_feed():
    """Fetch the latest CVEs and save them locally for patch recommendations."""
    try:
        response = requests.get(CVE_FEED_URL, timeout=5)
        if response.status_code == 200:
            data = response.json()
            LOCAL_DB.parent.mkdir(exist_ok=True)
            with LOCAL_DB.open("w") as f:
                json.dump(data, f, indent=2)
            print(f"CVE feed updated: {datetime.now()}")
        else:
            print(f"Failed to fetch CVE feed: {response.status_code}")
    except Exception as e:
        print(f"Error updating CVE feed: {e}")

if __name__ == "__main__":
    update_cve_feed()
