"""Gate animation frame generation independent from UI widgets."""

from __future__ import annotations

from dataclasses import dataclass

from qsym.domain.gates import Gate
from qsym.domain.qubit_state import QubitState


@dataclass(frozen=True, slots=True)
class AnimationFrame:
    """One intermediate state in a gate animation."""

    fraction: float
    state: QubitState


class AnimationController:
    """Generate physically meaningful intermediate states for gate animations."""

    def __init__(self, duration_ms: int = 700, frame_count: int = 36) -> None:
        self.duration_ms = duration_ms
        self.frame_count = max(2, frame_count)

    def frames(
        self,
        gate: Gate,
        initial: QubitState,
        angle: float | None = None,
    ) -> list[AnimationFrame]:
        """Return fractional SU(2) animation frames for a gate."""
        frames: list[AnimationFrame] = []
        for index in range(self.frame_count + 1):
            fraction = index / self.frame_count
            state = initial.apply_unitary(gate.animation_matrix(fraction, angle))
            frames.append(AnimationFrame(fraction=fraction, state=state))
        return frames
