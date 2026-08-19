#!/usr/bin/env python3
"""Run a console simulation of the fire detection state machine."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from fire_detector import DetectorConfig, FireDetector, SensorReading  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trigger", type=float, default=0.70)
    parser.add_argument("--clear", type=float, default=0.55)
    args = parser.parse_args()

    detector = FireDetector(
        DetectorConfig(
            trigger_threshold=args.trigger,
            clear_threshold=args.clear,
            confirm_samples=3,
            sample_window=5,
        ),
        alarm_callback=lambda on: print("  -> BUZZER:", "ON" if on else "OFF"),
    )

    # Demonstration sequence only; these are normalized synthetic values.
    sequence = [0.08, 0.10, 0.12, 0.25, 0.42, 0.74, 0.82, 0.88, 0.91,
                0.86, 0.40, 0.30, 0.20, 0.12]

    print("Fire Detector & Alert System — Python simulation")
    print("-" * 56)
    for i, value in enumerate(sequence, 1):
        event = detector.update(SensorReading(value))
        print(f"{i:02d}  raw={value:.2f}  avg={detector.averaged_flame:.2f}"
              f"  state={detector.state.value}")
        if event:
            print(f"     EVENT: {event.state.value} ({detector.lcd_message()})")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
