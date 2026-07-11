# AGENTS.md

Future contributors and coding agents working on QSym must:

- Preserve the modular architecture and `src` layout.
- Keep the quantum engine independent from the PySide6 GUI.
- Add tests for every new gate, mathematical operation, or history behavior.
- Run formatting, linting, type checking, and tests before completion.
- Preserve Windows compatibility and PowerShell-friendly commands.
- Avoid unnecessary dependencies, especially in the core simulator.
- Use English for repository artifacts, identifiers, comments, UI labels, and docs.
- Update documentation when behavior changes.
- Never replace mathematically correct rotations with visual linear interpolation.
- Avoid modifying unrelated files.
- Report assumptions, validation results, and any known limitations.
