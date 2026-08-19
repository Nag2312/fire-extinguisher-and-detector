# Fire Detector & Alert System

A polished reference implementation of the **Fire Detector and Alert System** mini-project described in the supplied VTU Department of Electronics and Communication Engineering presentation.

> **Source basis:** the supplied presentation defines the system around an **Arduino Uno, flame sensor, buzzer and LCD**, with the goal of early fire detection and immediate local alerting. It also lists applications such as hospitals, warehouses, schools/colleges and laboratories, and future extensions including GPS tracking, IoT monitoring, wireless sensor networks, SMS and mobile-app alerts. See `docs/source-notes.md` for a source-grounded extraction.

## What is included

```text
fire-detector-alert-system/
├── assets/
│   ├── architecture.svg          # custom vector system illustration
│   ├── detection-flow.svg        # custom detection sequence illustration
│   └── system_3d.png             # generated 3D concept illustration
├── docs/
│   ├── source-notes.md            # what the supplied presentation actually supports
│   └── source-material/
│       └── Firedetector.pptx
├── scripts/
│   ├── create_3d_illustration.py # reproducible 3D render
│   └── simulate.py                # runnable project demonstration
├── src/fire_detector/
│   ├── __init__.py
│   └── core.py                    # working detection + alert state machine
├── tests/
│   └── test_core.py
├── .gitignore
├── LICENSE
├── pyproject.toml
└── README.md
```

## System concept

The project is intentionally kept close to the supplied presentation:

**Flame sensor → Arduino-class decision logic → LCD status + buzzer alert**

The Python implementation acts as a software reference model for the same decision flow. It adds two engineering safeguards that are useful for a robust prototype:

- **Moving-average smoothing** to reduce single-sample noise.
- **Confirmation + hysteresis** so one noisy sample does not immediately create or clear an alarm.

The source presentation does **not** define a numeric sensor threshold, sampling frequency, GPIO mapping or display interface details. Those values are therefore configurable in the Python reference implementation rather than presented as facts.

## Run it

Python 3.10+ is recommended.

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux/macOS
source .venv/bin/activate

pip install -e .
python scripts/simulate.py
```

Example:

```text
Fire Detector & Alert System — Python simulation
--------------------------------------------------------
01  raw=0.08  avg=0.08  state=SAFE
...
07  raw=0.82  avg=0.63  state=SAFE
08  raw=0.88  avg=0.70  state=SAFE
09  raw=0.91  avg=0.79  state=FIRE
     EVENT: FIRE (FIRE ALERT  FLAME=0.79)
     -> BUZZER: ON
...
```

Run tests:

```bash
pytest
```

Generate the 3D illustration:

```bash
python scripts/create_3d_illustration.py
```

## Core logic

`src/fire_detector/core.py` implements:

1. Normalize the incoming flame signal to `[0, 1]`.
2. Keep a configurable moving window.
3. Average the window to suppress isolated spikes.
4. Require multiple confirmed samples above the trigger level before entering `FIRE`.
5. Use a lower clear threshold so the alarm does not chatter around a single boundary.
6. Invoke an alarm callback and expose an LCD-friendly status string.

This design makes the detection engine independent of Arduino GPIO, LCD libraries or a particular sensor board. That separation makes it easy to test now and connect to hardware later.

## Hardware mapping

The supplied project presentation names:

| Block | Role |
|---|---|
| Arduino Uno | Controller / decision logic |
| Flame sensor | Fire/flame detection input |
| Buzzer | Immediate audible alert |
| LCD | Local status display |

A real deployment still needs electrical validation, sensor calibration, power-failure handling, enclosure design, EMC considerations, and an appropriately engineered fire-safety interface. This repository is a prototype/reference implementation, not a certified life-safety product.

## Future scope

The presentation proposes:

- GPS-based fire-location tracking
- IoT-based remote monitoring
- Wireless sensor networks
- SMS and mobile-app alerts

These are deliberately treated as future extensions rather than implemented claims.

## References from the supplied presentation

- J. Wang and L. Chen — “IoT based smart fire warning system” (2022)
- P. Karthik and M. Ramesh — “Multi-sensor fire detection and alarm system” (2021)
- Dimas Adiputra et al. — “Fire detection using image processing and machine learning” (2020)

The references above are transcribed from the supplied presentation; bibliographic metadata was not independently verified in this repository.
