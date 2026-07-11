"""Extensible registry for single-qubit gates."""

from __future__ import annotations

from collections.abc import Iterable

from qsym.domain.gates import Gate, default_gates


class GateRegistry:
    """Lookup service for registered gates."""

    def __init__(self, gates: Iterable[Gate] | None = None) -> None:
        self._gates: dict[str, Gate] = {}
        for gate in gates or default_gates():
            self.register(gate)

    def register(self, gate: Gate) -> None:
        """Register or replace a gate."""
        self._gates[gate.key] = gate

    def get(self, key: str) -> Gate:
        """Return a gate by key."""
        try:
            return self._gates[key]
        except KeyError as exc:
            msg = f"Unknown gate: {key}"
            raise KeyError(msg) from exc

    def all(self) -> list[Gate]:
        """Return all gates in insertion order."""
        return list(self._gates.values())

    def fixed_gates(self) -> list[Gate]:
        """Return non-parameterized gates."""
        return [gate for gate in self._gates.values() if not gate.parameterized]

    def parameterized_gates(self) -> list[Gate]:
        """Return parameterized gates."""
        return [gate for gate in self._gates.values() if gate.parameterized]
