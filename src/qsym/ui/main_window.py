"""Main PySide6 window for QSym."""

from __future__ import annotations

import logging
from collections.abc import Callable

from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QAction, QKeySequence
from PySide6.QtWidgets import (
    QApplication,
    QCheckBox,
    QHBoxLayout,
    QMainWindow,
    QSplitter,
    QVBoxLayout,
    QWidget,
)

from qsym.application.animation_controller import AnimationController, AnimationFrame
from qsym.application.commands import GateTransition
from qsym.application.simulator import Simulator
from qsym.domain.math_utils import RealVector
from qsym.infrastructure.settings import AppSettings
from qsym.ui.theme import ThemeName, apply_theme, get_theme
from qsym.ui.widgets.bloch_widget import BlochWidget
from qsym.ui.widgets.gate_panel import GatePanel
from qsym.ui.widgets.history_widget import HistoryWidget
from qsym.ui.widgets.probability_widget import ProbabilityWidget
from qsym.ui.widgets.state_panel import StatePanel

LOGGER = logging.getLogger(__name__)


class MainWindow(QMainWindow):
    """Main application window that binds UI widgets to simulator services."""

    def __init__(
        self,
        simulator: Simulator | None = None,
        settings: AppSettings | None = None,
    ) -> None:
        super().__init__()
        self._settings = settings or AppSettings()
        self._simulator = simulator or Simulator()
        self._animation = AnimationController(
            duration_ms=self._settings.animation_duration_ms,
            frame_count=self._settings.animation_frames,
        )
        self._timer = QTimer(self)
        self._timer.timeout.connect(self._advance_animation)
        self._frames: list[AnimationFrame] = []
        self._trajectory: list[RealVector] = []
        self._frame_index = 0
        self._active_transition: GateTransition | None = None
        self._paused = False
        self._theme_name: ThemeName = "dark"

        self.setWindowTitle("QSym - Interactive Single-Qubit Gate Simulator")
        self.resize(1300, 820)

        self._gate_panel = GatePanel(self._simulator.registry)
        self._bloch_widget = BlochWidget()
        self._probability_widget = ProbabilityWidget()
        self._state_panel = StatePanel()
        self._history_widget = HistoryWidget()
        self._theme_switch = QCheckBox("Dark theme")
        self._theme_switch.setChecked(True)
        self._theme_switch.setToolTip("Toggle dark and light theme")

        self._build_layout()
        self._connect_signals()
        self._install_shortcuts()
        self._apply_visual_theme()
        self._refresh_all()

    def _build_layout(self) -> None:
        central = QWidget()
        main_layout = QVBoxLayout(central)
        theme_bar = QWidget()
        theme_layout = QHBoxLayout(theme_bar)
        theme_layout.setContentsMargins(0, 0, 0, 0)
        theme_layout.addStretch(1)
        theme_layout.addWidget(self._theme_switch, alignment=Qt.AlignmentFlag.AlignRight)

        splitter = QSplitter()

        left = QWidget()
        left_layout = QVBoxLayout(left)
        left_layout.addWidget(self._gate_panel)

        center = QWidget()
        center_layout = QVBoxLayout(center)
        center_layout.addWidget(self._bloch_widget)

        right = QWidget()
        right_layout = QVBoxLayout(right)
        right_layout.addWidget(self._probability_widget)
        right_layout.addWidget(self._state_panel)

        splitter.addWidget(left)
        splitter.addWidget(center)
        splitter.addWidget(right)
        splitter.setSizes([260, 760, 320])

        main_layout.addWidget(theme_bar)
        main_layout.addWidget(splitter, stretch=1)
        main_layout.addWidget(self._history_widget)
        self.setCentralWidget(central)

    def _connect_signals(self) -> None:
        self._gate_panel.gate_requested.connect(self._on_gate_requested)
        self._gate_panel.reset_requested.connect(self._on_reset)
        self._gate_panel.undo_requested.connect(self._on_undo)
        self._gate_panel.redo_requested.connect(self._on_redo)
        self._gate_panel.measure_requested.connect(self._on_measure)
        self._gate_panel.pause_requested.connect(self._toggle_pause)
        self._theme_switch.toggled.connect(self._on_theme_toggled)

    def _install_shortcuts(self) -> None:
        shortcuts: list[tuple[str, QKeySequence.StandardKey | QKeySequence, Callable[[], None]]] = [
            ("Undo", QKeySequence.StandardKey.Undo, self._on_undo),
            ("Redo", QKeySequence.StandardKey.Redo, self._on_redo),
            ("Reset", QKeySequence("R"), self._on_reset),
            ("Pause", QKeySequence("Space"), self._toggle_pause),
        ]
        for name, sequence, callback in shortcuts:
            action = QAction(name, self)
            action.setShortcut(sequence)
            action.triggered.connect(callback)
            self.addAction(action)

    def _on_theme_toggled(self, checked: bool) -> None:
        theme_name: ThemeName = "dark" if checked else "light"
        if theme_name == self._theme_name:
            return
        self._theme_name = theme_name
        app = QApplication.instance()
        if isinstance(app, QApplication):
            theme = apply_theme(app, self._theme_name)
        else:
            theme = get_theme(self._theme_name)
        self._bloch_widget.set_theme(theme)
        self._probability_widget.set_theme(theme)
        self._refresh_all()

    def _apply_visual_theme(self) -> None:
        theme = get_theme(self._theme_name)
        self._bloch_widget.set_theme(theme)
        self._probability_widget.set_theme(theme)

    def _on_gate_requested(self, gate_key: str, angle: object) -> None:
        if self._timer.isActive():
            return
        numeric_angle = float(angle) if isinstance(angle, (int, float)) else None
        try:
            transition = self._simulator.apply_gate(gate_key, numeric_angle)
        except (KeyError, ValueError) as exc:
            LOGGER.exception("Gate application failed: %s", exc)
            return

        self._active_transition = transition
        self._frames = self._animation.frames(transition.gate, transition.before, transition.angle)
        self._trajectory = []
        self._frame_index = 0
        self._paused = False
        self._gate_panel.set_controls_enabled(False)
        interval = max(1, self._settings.animation_duration_ms // max(1, len(self._frames)))
        self._timer.start(interval)

    def _advance_animation(self) -> None:
        if self._paused:
            return
        if self._frame_index >= len(self._frames):
            self._finish_animation()
            return
        frame = self._frames[self._frame_index]
        self._trajectory.append(frame.state.bloch_vector)
        self._update_visual_state(frame.state, self._trajectory)
        self._frame_index += 1

    def _finish_animation(self) -> None:
        self._timer.stop()
        self._gate_panel.set_controls_enabled(True)
        if self._active_transition is not None:
            self._update_visual_state(self._active_transition.after, self._trajectory)
        self._active_transition = None
        self._refresh_history()

    def _toggle_pause(self) -> None:
        if self._timer.isActive():
            self._paused = not self._paused

    def _on_measure(self) -> None:
        if self._timer.isActive():
            return
        result = self._simulator.measure()
        self._refresh_all(measurement=f"Measured {result.bit}")

    def _on_reset(self) -> None:
        if self._timer.isActive():
            return
        self._simulator.reset()
        self._trajectory = []
        self._refresh_all()

    def _on_undo(self) -> None:
        if self._timer.isActive():
            return
        if self._simulator.undo():
            self._trajectory = []
            self._refresh_all()

    def _on_redo(self) -> None:
        if self._timer.isActive():
            return
        if self._simulator.redo():
            self._trajectory = []
            self._refresh_all()

    def _refresh_all(self, measurement: str | None = None) -> None:
        state = self._simulator.state
        self._update_visual_state(state, [])
        self._state_panel.update_state(state, measurement)
        self._refresh_history()

    def _update_visual_state(self, state: object, trajectory: list[RealVector]) -> None:
        typed_state = state  # keeps PySide signal payloads away from domain types
        from qsym.domain.qubit_state import QubitState

        if not isinstance(typed_state, QubitState):
            return
        self._bloch_widget.update_state(typed_state, trajectory)
        self._probability_widget.update_probabilities(typed_state.probabilities)
        measurement = (
            f"Measured {self._simulator.last_measurement.bit}"
            if self._simulator.last_measurement is not None
            else None
        )
        self._state_panel.update_state(typed_state, measurement)

    def _refresh_history(self) -> None:
        self._history_widget.update_timeline(self._simulator.timeline())
