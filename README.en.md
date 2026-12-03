# Project name

[Español](README.md) · **English**

[![CI](https://github.com/riveoca/plantilla-python/actions/workflows/ci.yml/badge.svg)](https://github.com/riveoca/plantilla-python/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/riveoca/plantilla-python?label=release)](https://github.com/riveoca/plantilla-python/releases)
![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

One line that says what the project does and who it is for.

<!-- Demo: record a short GIF (10 to 15 seconds) and put it here.
![Demo](docs/demo.gif)
-->

> This repository is a **template** for my Python projects. The guide to using it is in Spanish:
> [COMO_USAR_PLANTILLA.md](COMO_USAR_PLANTILLA.md).

## What it does

- First feature.
- Second feature.
- Third feature.

## Tech stack

- Python 3.11 or newer
- python-dotenv for configuration
- pytest and pytest-cov for tests
- ruff for linting and formatting
- pre-commit and GitHub Actions to check every change

## Installation

```bash
python -m venv .venv
source .venv/bin/activate        # On Windows: .venv\Scripts\activate
pip install -e ".[dev]"
cp .env.example .env              # Then edit .env with your values
pre-commit install
```

### In GitHub Codespaces

Open the project in the browser with everything installed, no local setup needed:

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/riveoca/plantilla-python?quickstart=1)

## Usage

```bash
mi-proyecto
```

It reads `NOMBRE_USUARIO` from the `.env` file and prints a greeting.

## Development

| Command | What it does |
|---|---|
| `pytest` | Runs the tests and shows coverage |
| `ruff check .` | Checks for errors and bad practices |
| `ruff check --fix .` | Fixes what can be fixed automatically |
| `ruff format .` | Formats the code |
| `pre-commit run --all-files` | Runs every commit check |

## Status

- [x] Base structure with tests and CI
- [ ] First working version
- [ ] Demo in the README

## Author

**Iker Rivera**: [riveoca.github.io](https://riveoca.github.io) · [GitHub](https://github.com/riveoca)

MIT License.
