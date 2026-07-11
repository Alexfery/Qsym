# QSym

QSym is an interactive desktop simulator for learning and inspecting
single-qubit gates on a 3D Bloch sphere. It is built as a portfolio-grade
Python project rather than a disposable script: the quantum engine is separate
from the GUI, the gate catalog is extensible, and the mathematics is covered by
deterministic tests.

## Key Features

- Windows-native PySide6 desktop interface.
- Matplotlib 3D Bloch sphere embedded in Qt.
- Live state arrow, current gate trajectory, and canonical state labels.
- NumPy implementation of single-qubit state vectors, probabilities, Bloch
  coordinates, gates, and computational-basis measurement.
- Exact final gate application plus SU(2)-based fractional animation frames.
- Fixed gates: I, X, Y, Z, H, S, Sdg, T, Tdg.
- Parameterized rotations: Rx, Ry, Rz.
- Live probability chart for measuring `|0>` and `|1>`.
- Undo, redo, reset, measurement collapse, and gate-history timeline.
- Runtime dark/light theme switch for the Qt shell and embedded charts.
- pytest, ruff, mypy, coverage, and GitHub Actions configuration.

## Screenshots

Screenshots will be added after the first packaged Windows build.

- Main Bloch sphere workspace: placeholder
- Gate controls and state analysis: placeholder
- Measurement collapse example: placeholder

## Architecture Overview

The project uses a `src` layout:

- `qsym.domain`: pure quantum mathematics and value objects.
- `qsym.application`: simulator state, history, commands, and animation frames.
- `qsym.visualization`: Matplotlib renderers.
- `qsym.ui`: PySide6 widgets and main window.
- `qsym.infrastructure`: settings and logging.

UI widgets do not own quantum truth. They ask the application simulator to apply
gates, measure, reset, undo, and redo. This keeps future backends such as Qiskit
validation, OpenQASM import, or multi-qubit engines possible without rewriting
the desktop shell.

## Mathematical Overview

QSym represents a qubit as:

```text
|psi> = alpha|0> + beta|1>
```

with:

```text
|alpha|^2 + |beta|^2 = 1
```

The Bloch coordinates are computed directly:

```text
x = 2 Re(conj(alpha) beta)
y = 2 Im(conj(alpha) beta)
z = |alpha|^2 - |beta|^2
```

Rotation animation uses fractional SU(2) evolution:

```text
U(t) = cos(t angle / 2) I - i sin(t angle / 2) (n . sigma)
```

The exact final state is still calculated from the gate matrix, avoiding visual
drift from animation frames.

## Windows Setup

From PowerShell in the project folder:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

If `py -3.11` is unavailable, use any installed Python 3.11 or newer:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

## PyCharm Setup

1. Open the repository folder in PyCharm.
2. Set the interpreter to `.venv\Scripts\python.exe`.
3. Mark `src` as a Sources Root if PyCharm does not detect it automatically.
4. Use the run command `python -m qsym`.

## Run

```powershell
.\.venv\Scripts\Activate.ps1
python -m qsym
```

## Validate

```powershell
python -m pytest
python -m ruff check .
python -m ruff format --check .
python -m mypy src tests
```

## Controls

- Gate buttons apply fixed gates: I, X, Y, Z, H, S, Sdg, T, Tdg.
- Rotation controls apply Rx, Ry, or Rz with degrees, radians, or pi multiples.
- Reset returns to `|0>`.
- Undo and redo traverse gate and measurement history.
- Measure collapses the state to `|0>` or `|1>`.
- Dark theme toggles between dark and light UI colors.
- `Ctrl+Z`: undo.
- `Ctrl+Y`: redo.
- `R`: reset.
- `Space`: pause or resume an active animation.

## Engineering Decisions

- The core simulator does not depend on Qiskit. NumPy is used directly to show
  the single-qubit linear algebra.
- Gate metadata lives in a registry, so new gates do not require main-window
  changes.
- Measurement has injectable randomness for deterministic tests.
- History is snapshot-based for clarity and reliable undo/redo.
- The renderer is designed around Bloch vectors, so future mixed-state support
  can place vectors inside the sphere.

## Roadmap

See `ROADMAP.md` for future milestones including repeated-shot histograms,
custom initial states, circuit editing, Qiskit interoperability, noise channels,
density matrices, multi-qubit states, algorithms, OpenQASM, and packaged Windows
executables.
