# laika_py

Python geometry kernel. Published to [PyPI](https://pypi.org/project/laika-py/) automatically on every push to main.

## Install

```bash
pip install laika-py
```

## Development Setup

```bash
uv venv uvlaika --python 3.11
source uvlaika/bin/activate   # macOS/Linux
source uvlaika/Scripts/activate  # Windows (Git Bash)

uv pip install -e .
```

## Test

```bash
pytest -v
```
