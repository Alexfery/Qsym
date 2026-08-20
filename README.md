# QSym

QSym is an interactive desktop simulator for learning and inspecting
single-qubit gates on a 3D Bloch sphere. The quantum engine is separate from the
GUI, the gate catalog is extensible, and the mathematics is covered by
deterministic tests.

## Quick Start

Requires Python 3.11+ (via `PATH` or the `py` launcher). From PowerShell in the
project folder:

```powershell
.\setup.ps1   # create .venv and install everything (run once)
.\run.ps1     # launch the app
```

Helper scripts:

- `.\setup.ps1` — creates `.venv` and installs QSym with dev dependencies. Safe
  to re-run; pass `-Recreate` to rebuild from scratch.
- `.\run.ps1` — launches the app (auto-runs setup if `.venv` is missing).
- `.\validate.ps1` — runs the quality gate: pytest, ruff, format check, mypy.

If PowerShell blocks the scripts, allow them for the session:
`Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`.

## Features

- Windows-native PySide6 interface with a Matplotlib 3D Bloch sphere embedded
  in Qt.
- Live state arrow, gate trajectory, canonical state labels, and a `|0>`/`|1>`
  measurement-probability chart.
- Fixed gates (I, X, Y, Z, H, S, Sdg, T, Tdg) and parameterized rotations
  (Rx, Ry, Rz).
- Exact gate application plus SU(2)-based fractional animation frames.
- Undo, redo, reset, measurement collapse, and a gate-history timeline.
- Runtime dark/light theme switch for the shell and embedded charts.

## Controls

- Gate buttons apply fixed gates; rotation controls take degrees, radians, or
  pi multiples.
- Measure collapses the state to `|0>` or `|1>`; Reset returns to `|0>`.
- `Ctrl+Z` undo, `Ctrl+Y` redo, `R` reset, `Space` pause/resume animation.

## Architecture

The project uses a `src` layout:

- `qsym.domain` — pure quantum mathematics and value objects.
- `qsym.application` — simulator state, history, commands, animation frames.
- `qsym.visualization` — Matplotlib renderers.
- `qsym.ui` — PySide6 widgets and main window.
- `qsym.infrastructure` — settings and logging.

UI widgets do not own quantum truth: they ask the application simulator to apply
gates, measure, reset, undo, and redo. This keeps future backends (Qiskit
validation, OpenQASM import, multi-qubit engines) possible without rewriting the
desktop shell.

Design notes: the core simulator uses NumPy directly rather than Qiskit; gate
metadata lives in a registry so new gates need no main-window changes;
measurement takes injectable randomness for deterministic tests; and history is
snapshot-based for reliable undo/redo.

## Mathematics

A qubit is `|psi> = alpha|0> + beta|1>` with `|alpha|^2 + |beta|^2 = 1`. Bloch
coordinates are computed directly:

```text
x = 2 Re(conj(alpha) beta)
y = 2 Im(conj(alpha) beta)
z = |alpha|^2 - |beta|^2
```

Rotation animation uses fractional SU(2) evolution,
`U(t) = cos(t angle/2) I - i sin(t angle/2) (n . sigma)`, while the exact final
state is still computed from the gate matrix to avoid visual drift.

## Development

Manual environment setup (equivalent to `setup.ps1`):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

Run and validate:

```powershell
python -m qsym
python -m pytest
python -m ruff check .
python -m ruff format --check .
python -m mypy src tests
```

In PyCharm, set the interpreter to `.venv\Scripts\python.exe`, mark `src` as a
Sources Root if needed, and run `python -m qsym`.

## Roadmap

See `ROADMAP.md` for planned milestones: repeated-shot histograms, custom
initial states, circuit editing, Qiskit interoperability, noise channels,
density matrices, multi-qubit states, OpenQASM, and packaged Windows executables.
