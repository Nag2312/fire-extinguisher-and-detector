from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from statistics import mean
from typing import Callable, Optional


class AlertState(str, Enum):
    SAFE = "SAFE"
    FIRE = "FIRE"


@dataclass(frozen=True)
class SensorReading:
    """Normalized sensor input.

    ``flame`` is a normalized intensity in [0, 1]. The source presentation
    identifies a flame sensor but does not specify its electrical range or
    trigger threshold, so the Python reference implementation makes these
    values explicit and configurable.
    """
    flame: float


@dataclass(frozen=True)
class DetectorConfig:
    trigger_threshold: float = 0.70
    clear_threshold: float = 0.55
    confirm_samples: int = 3
    sample_window: int = 5

    def __post_init__(self) -> None:
        if not 0 <= self.clear_threshold < self.trigger_threshold <= 1:
            raise ValueError(
                "Require 0 <= clear_threshold < trigger_threshold <= 1"
            )
        if self.confirm_samples < 1:
            raise ValueError("confirm_samples must be >= 1")
        if self.sample_window < 1:
            raise ValueError("sample_window must be >= 1")


@dataclass(frozen=True)
class DetectionEvent:
    state: AlertState
    averaged_flame: float
    raw_flame: float
    sample_count: int


class FireDetector:
    """Small, testable state machine for a flame-sensor alarm system.

    Flow:
        sensor reading -> smoothing -> confirmation -> alert state
                       -> alarm callback + LCD-friendly status string
    """

    def __init__(
        self,
        config: DetectorConfig | None = None,
        alarm_callback: Optional[Callable[[bool], None]] = None,
    ) -> None:
        self.config = config or DetectorConfig()
        self.alarm_callback = alarm_callback
        self._window: list[float] = []
        self._above_threshold_count = 0
        self._state = AlertState.SAFE

    @property
    def state(self) -> AlertState:
        return self._state

    @property
    def alarm_active(self) -> bool:
        return self._state == AlertState.FIRE

    @property
    def averaged_flame(self) -> float:
        return mean(self._window) if self._window else 0.0

    def update(self, reading: SensorReading) -> DetectionEvent | None:
        x = min(1.0, max(0.0, reading.flame))
        self._window.append(x)
        self._window = self._window[-self.config.sample_window:]
        avg = self.averaged_flame

        if self._state == AlertState.SAFE:
            self._above_threshold_count = (
                self._above_threshold_count + 1
                if avg >= self.config.trigger_threshold
                else 0
            )
            if self._above_threshold_count >= self.config.confirm_samples:
                self._set_state(AlertState.FIRE)
                return DetectionEvent(
                    AlertState.FIRE, avg, x, len(self._window)
                )
        else:
            # Hysteresis: the signal must fall below a lower threshold
            # before the alarm clears.
            if avg <= self.config.clear_threshold:
                self._above_threshold_count = 0
                self._set_state(AlertState.SAFE)
                return DetectionEvent(
                    AlertState.SAFE, avg, x, len(self._window)
                )

        return None

    def lcd_message(self) -> str:
        if self.alarm_active:
            return f"FIRE ALERT  FLAME={self.averaged_flame:.2f}"
        return f"SYSTEM SAFE  FLAME={self.averaged_flame:.2f}"

    def _set_state(self, state: AlertState) -> None:
        if state == self._state:
            return
        self._state = state
        if self.alarm_callback is not None:
            self.alarm_callback(state == AlertState.FIRE)
