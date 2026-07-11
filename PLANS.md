# QSym Implementation Plan

## Scope

Build the first production-quality MVP of QSym, a Windows-native PySide6
desktop application for interactively simulating single-qubit gates on the
Bloch sphere.

## Steps

1. Inspect the existing repository and preserve useful files.
2. Create a `src` layout with package metadata, linting, typing, and test config.
3. Implement the NumPy quantum domain model first: state vectors, gates,
   Bloch coordinates, probabilities, global phase comparisons, and measurement.
4. Add application services for gate application, measurement, reset, undo,
   redo, history, and animation-frame generation.
5. Add Matplotlib renderers for the Bloch sphere, trajectory, and probability
   chart.
6. Add PySide6 widgets and a main window that uses application services through
   signals and slots.
7. Add unit and integration tests for required gate behavior, numerical
   correctness, history, and measurement collapse.
8. Add documentation for setup, architecture, quantum math, roadmap, and future
   agent expectations.
9. Run tests, linting, type checking, and startup smoke checks, then fix issues.

## Repository Findings

The initial repository contained only PyCharm metadata, a local `.venv`, and
PyCharm's sample `main.py`. The sample launcher was replaced by a compatibility
entry point that delegates to `qsym.main`.
