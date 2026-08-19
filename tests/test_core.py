import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from fire_detector import DetectorConfig, FireDetector, SensorReading, AlertState


def test_requires_confirmation_before_fire():
    d = FireDetector(DetectorConfig(confirm_samples=3, sample_window=1))
    assert d.update(SensorReading(0.80)) is None
    assert d.state == AlertState.SAFE
    assert d.update(SensorReading(0.80)) is None
    assert d.state == AlertState.SAFE
    event = d.update(SensorReading(0.80))
    assert event is not None
    assert d.state == AlertState.FIRE


def test_hysteresis_clears_only_below_clear_threshold():
    d = FireDetector(DetectorConfig(confirm_samples=1, sample_window=1))
    assert d.update(SensorReading(0.90)).state == AlertState.FIRE
    assert d.update(SensorReading(0.60)) is None
    assert d.state == AlertState.FIRE
    assert d.update(SensorReading(0.50)).state == AlertState.SAFE


def test_clamps_input_range():
    d = FireDetector(DetectorConfig(confirm_samples=1, sample_window=1))
    event = d.update(SensorReading(5.0))
    assert event is not None
    assert event.averaged_flame == 1.0
