"""Gate-control panel."""

from __future__ import annotations

import math

from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QComboBox,
    QDoubleSpinBox,
    QGridLayout,
    QGroupBox,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from qsym.domain.gate_registry import GateRegistry


class GatePanel(QWidget):
    """Left-side controls for fixed gates, rotations, and simulator actions."""

    gate_requested = Signal(str, object)
    reset_requested = Signal()
    undo_requested = Signal()
    redo_requested = Signal()
    measure_requested = Signal()
    pause_requested = Signal()

    def __init__(self, registry: GateRegistry, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._registry = registry
        self._controls: list[QWidget] = []

        layout = QVBoxLayout(self)
        layout.addWidget(self._build_fixed_gate_group())
        layout.addWidget(self._build_rotation_group())
        layout.addWidget(self._build_actions_group())
        layout.addStretch(1)

    def set_controls_enabled(self, enabled: bool) -> None:
        """Enable or disable gate-producing controls during animations."""
        for control in self._controls:
            control.setEnabled(enabled)

    def _build_fixed_gate_group(self) -> QGroupBox:
        group = QGroupBox("Gates")
        grid = QGridLayout(group)
        for index, gate in enumerate(self._registry.fixed_gates()):
            button = QPushButton(gate.display_name)
            button.setToolTip(gate.description)
            button.clicked.connect(
                lambda _checked=False, key=gate.key: self.gate_requested.emit(key, None)
            )
            self._controls.append(button)
            grid.addWidget(button, index // 3, index % 3)
        return group

    def _build_rotation_group(self) -> QGroupBox:
        group = QGroupBox("Rotations")
        layout = QGridLayout(group)

        self._rotation_gate = QComboBox()
        for gate in self._registry.parameterized_gates():
            self._rotation_gate.addItem(gate.display_name, gate.key)
        self._angle_value = QDoubleSpinBox()
        self._angle_value.setRange(-720.0, 720.0)
        self._angle_value.setDecimals(4)
        self._angle_value.setValue(90.0)
        self._angle_unit = QComboBox()
        self._angle_unit.addItems(["degrees", "radians", "pi multiples"])
        apply_button = QPushButton("Apply")
        apply_button.clicked.connect(self._emit_rotation)

        for control in (self._rotation_gate, self._angle_value, self._angle_unit, apply_button):
            self._controls.append(control)

        layout.addWidget(QLabel("Gate"), 0, 0)
        layout.addWidget(self._rotation_gate, 0, 1)
        layout.addWidget(QLabel("Angle"), 1, 0)
        layout.addWidget(self._angle_value, 1, 1)
        layout.addWidget(self._angle_unit, 2, 1)
        layout.addWidget(apply_button, 3, 0, 1, 2)
        return group

    def _build_actions_group(self) -> QGroupBox:
        group = QGroupBox("Actions")
        grid = QGridLayout(group)
        actions = [
            ("Reset", self.reset_requested),
            ("Undo", self.undo_requested),
            ("Redo", self.redo_requested),
            ("Measure", self.measure_requested),
            ("Pause", self.pause_requested),
        ]
        for index, (label, signal) in enumerate(actions):
            button = QPushButton(label)
            button.clicked.connect(signal.emit)
            if label in {"Reset", "Undo", "Redo", "Measure"}:
                self._controls.append(button)
            grid.addWidget(button, index // 2, index % 2)
        return group

    def _emit_rotation(self) -> None:
        key = str(self._rotation_gate.currentData())
        angle = self._current_angle_radians()
        self.gate_requested.emit(key, angle)

    def _current_angle_radians(self) -> float:
        value = float(self._angle_value.value())
        unit = self._angle_unit.currentText()
        if unit == "degrees":
            return math.radians(value)
        if unit == "pi multiples":
            return value * math.pi
        return value
