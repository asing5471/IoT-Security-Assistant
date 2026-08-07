from typing import List
from .models import Device

# Map known vulnerabilities to patch recommendations
VULN_PATCHES = {
    "Telnet port open (unsecured access)": "Disable Telnet or switch to SSH.",
    "Unsecured HTTP interface": "Enable HTTPS and enforce strong authentication.",
    "Exposed web login portal": "Change default credentials and enable two-factor authentication."
}

def recommend_patches(device: Device) -> List[str]:
    """
    Generate actionable patch recommendations for a device based on its vulnerabilities.
    """
    if not device.vulnerabilities:
        return ["No action required; device appears secure."]
    
    recommendations = []
    for vuln in device.vulnerabilities:
        patch = VULN_PATCHES.get(vuln, "Manual review required for this vulnerability.")
        recommendations.append(patch)
    
    return recommendations
