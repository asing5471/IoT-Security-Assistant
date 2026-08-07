import requests
from typing import List
from .models import Device
from .patch_recommendations import VULN_PATCHES

CVE_API_URL = "https://cve.circl.lu/api/cve/"

def fetch_cve_info(vuln_name: str) -> str:
    """
    Query a CVE database for related CVEs and provide recommended patches.
    Returns a string summary of recommended actions.
    """
    try:
        response = requests.get(f"{CVE_API_URL}{vuln_name}", timeout=3)
        if response.status_code == 200:
            data = response.json()
            summary = data.get("summary", "No CVE summary available")
            return f"CVE Info: {summary}"
    except Exception:
        return "Unable to fetch CVE information."
    return "No CVE data found."

def recommend_cve_patches(device: Device) -> List[str]:
    """
    Combine static patch recommendations with CVE-driven insights.
    """
    recommendations = []
    if device.vulnerabilities:
        for vuln in device.vulnerabilities:
            patch = VULN_PATCHES.get(vuln, "Manual review required")
            cve_info = fetch_cve_info(vuln.replace(" ", "_"))
            recommendations.append(f"{patch} | {cve_info}")
    else:
        recommendations.append("No action required; device appears secure.")
    return recommendations
