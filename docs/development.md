# Development

## Local Environment

Use Windows PowerShell:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

## Common Commands

Run the app:

```powershell
python -m qsym
```

Run tests:

```powershell
python -m pytest
```

Run linting and formatting checks:

```powershell
python -m ruff check .
python -m ruff format --check .
```

Run static typing:

```powershell
python -m mypy src tests
```

## Contribution Notes

- Keep quantum math out of Qt widgets.
- Prefer adding gates through `GateRegistry` and `Gate` metadata.
- Add deterministic tests for every new mathematical behavior.
- Preserve PowerShell-compatible setup and run instructions.
- Update docs when user-visible behavior changes.
