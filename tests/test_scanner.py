from src.scanner import discover_devices

def test_discover_devices(monkeypatch):
    """Basic test structure which mocks an ARP scan."""
    def mock_discover(network):
        return []
    monkeypatch.setattr("src.scanner.discover_devices", mock_discover)
    assert discover_devices("192.168.1.0/24") == []
