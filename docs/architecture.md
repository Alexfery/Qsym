# Architecture

QSym separates quantum mechanics, application state, rendering, and Qt UI.
That boundary is the most important design choice in the project.

## Module Responsibilities

`qsym.domain` contains the pure model:

- `qubit_state.py`: immutable normalized single-qubit states.
- `gates.py`: gate metadata and matrices.
- `gate_registry.py`: extensible gate lookup.
- `measurement.py`: computational-basis measurement with injectable randomness.
- `math_utils.py`: numerical helpers, Pauli matrices, Bloch conversion, and SU(2)
  rotation generation.

`qsym.application` contains use-case state:

- `simulator.py`: current state, gate application, measurement, reset, undo, redo.
- `history.py`: snapshot-based transition history.
- `commands.py`: transition result objects.
- `animation_controller.py`: fractional states for animation, independent of Qt.

`qsym.visualization` contains Matplotlib drawing code:

- `bloch_renderer.py`: sphere, axes, canonical labels, arrow, and trajectory.
- `probability_renderer.py`: measurement probability bars.
- `trajectory.py`: simple helpers for plotting vector sequences.

`qsym.ui` contains PySide6 widgets:

- `main_window.py`: signal wiring and animation timer.
- `widgets`: gate controls, Bloch canvas, probability chart, state analysis, and
  history timeline.
- `theme.py`: dark Qt palette and stylesheet.

`qsym.infrastructure` contains logging and settings.

## Data Flow

1. The user clicks a gate button or applies a parameterized rotation.
2. `GatePanel` emits a signal containing a gate key and optional angle.
3. `MainWindow` asks `Simulator` to apply the exact gate.
4. `Simulator` records a history snapshot and updates the canonical state.
5. `AnimationController` generates intermediate states from the pre-gate state.
6. A Qt timer displays each intermediate state through the Matplotlib widgets.
7. The final frame displays the exact simulator state, not accumulated animation
   coordinates.

Measurement follows the same source-of-truth rule: `Simulator` owns collapse and
history, while widgets only display the result.

## Extensibility

Adding a single-qubit gate should normally mean registering a new `Gate` with a
matrix factory and metadata, then adding tests. The main window and simulator do
not need gate-specific branches.

The renderer accepts Bloch vectors rather than assuming surface-only pure states.
That keeps a path open for density matrices and mixed states.
