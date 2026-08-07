from src.models import Device
from src.assessor import assess_device

def test_assess_device():
    device = Device(ip="127.0.0.1", mac="00:11:22:33:44:55", vendor="Test", open_ports=[23, 80])
    assess_device(device)
    assert isinstance(device.vulnerabilities, list)
