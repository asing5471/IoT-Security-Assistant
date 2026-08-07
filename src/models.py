from dataclasses import dataclass
from typing import List

@dataclass
class Device:
    ip: str
    mac: str
    vendor: str
    open_ports: List[int]
    vulnerabilities: List[str] = None
