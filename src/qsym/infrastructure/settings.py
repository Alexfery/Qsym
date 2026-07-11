"""Application settings."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class AppSettings:
    """Runtime settings that are safe to inject in tests."""

    animation_duration_ms: int = 700
    animation_frames: int = 36
