"""Normalized software resource model; not a physical energy model."""
from dataclasses import dataclass
import math


def fraction(value, name):
    if type(value) not in (int, float) or not math.isfinite(value) or not 0 <= value <= 1:
        raise ValueError(f'{name} must be a finite fraction in [0, 1]')
    return float(value)


@dataclass(frozen=True)
class PressureState:
    pressure: float
    headroom: float
    glitch: bool
    depth_limit: int


def evaluate(load, relief, cmin=0.2, hysteresis=0.05, previous_glitch=False):
    """Couple normalized load (+) and relief (-); flag inadequate headroom."""
    load, relief = fraction(load, 'load'), fraction(relief, 'relief')
    cmin, hysteresis = fraction(cmin, 'cmin'), fraction(hysteresis, 'hysteresis')
    if cmin + hysteresis > 1 or type(previous_glitch) is not bool:
        raise ValueError('invalid hysteresis or previous state')
    pressure = max(0.0, load - relief)
    headroom = 1.0 - pressure
    glitch = headroom < (cmin + hysteresis if previous_glitch else cmin)
    depth = 0 if glitch else 4 - math.floor(4 * pressure)
    return PressureState(pressure, headroom, glitch, depth)


def compression_pressure(state):
    """Translate the safety flag into the existing I06 search budget."""
    if not isinstance(state, PressureState):
        raise TypeError('PressureState required')
    return 1.0 if state.glitch else state.pressure
