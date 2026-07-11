"""Computational-basis measurement logic."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from qsym.domain.qubit_state import QubitState


class RandomSource(Protocol):
    """Small protocol for injectable deterministic measurement randomness."""

    def random(self) -> float:
        """Return a float in [0, 1)."""


@dataclass(frozen=True, slots=True)
class MeasurementResult:
    """Result of measuring a qubit in the computational basis."""

    bit: int
    probability: float
    collapsed_state: QubitState

    @property
    def label(self) -> str:
        """Return a display label for the result."""
        return f"|{self.bit}>"


class MeasurementService:
    """Measure a single qubit with injectable randomness."""

    def __init__(self, rng: RandomSource | None = None) -> None:
        import random

        self._rng: RandomSource = rng or random.Random()

    def measure(self, state: QubitState) -> MeasurementResult:
        """Measure and collapse a state in the computational basis."""
        p0, p1 = state.probabilities
        sample = self._rng.random()
        if sample < p0:
            return MeasurementResult(0, p0, QubitState.zero())
        return MeasurementResult(1, p1, QubitState.one())
