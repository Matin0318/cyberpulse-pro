import pytest
from cyberpulse.core import CyberPulseEngine

def test_engine():
    engine = CyberPulseEngine()
    stats = engine.get_system_stats()
    assert "cpu_percent" in stats
    assert "ram_percent" in stats
    assert "disk_percent" in stats
    assert isinstance(stats["hostname"], str)
