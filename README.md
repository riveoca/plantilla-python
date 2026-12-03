# Nombre del proyecto

**Español** · [English](README.en.md)

[![CI](https://github.com/riveoca/plantilla-python/actions/workflows/ci.yml/badge.svg)](https://github.com/riveoca/plantilla-python/actions/workflows/ci.yml)
[![Versión](https://img.shields.io/github/v/release/riveoca/plantilla-python?label=versión)](https://github.com/riveoca/plantilla-python/releases)
![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
[![Licencia: MIT](https://img.shields.io/badge/Licencia-MIT-green.svg)](LICENSE)

Una línea que diga qué hace el proyecto y para quién.

<!-- Demo: graba un GIF corto (10 a 15 segundos) y ponlo aquí.
![Demo](docs/demo.gif)
-->

> Este repositorio es una **plantilla**. Para empezar un proyecto nuevo con ella, lee
> [COMO_USAR_PLANTILLA.md](COMO_USAR_PLANTILLA.md).

## Qué hace

- Primera funcionalidad.
- Segunda funcionalidad.
- Tercera funcionalidad.

## Tecnologías

- Python 3.11 o superior
- python-dotenv para la configuración
- pytest y pytest-cov para las pruebas
- ruff para revisar y formatear el código
- pre-commit y GitHub Actions para revisar cada cambio

## Instalación

```bash
python -m venv .venv
source .venv/bin/activate        # En Windows: .venv\Scripts\activate
pip install -e ".[dev]"
cp .env.example .env              # Luego edita .env con tus valores
pre-commit install
```

### En GitHub Codespaces

Abre el proyecto en el navegador con todo instalado, sin configurar nada en tu equipo:

[![Abrir en GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/riveoca/plantilla-python?quickstart=1)

## Uso

```bash
mi-proyecto
```

Lee `NOMBRE_USUARIO` del archivo `.env` y muestra un saludo.

## Desarrollo

| Comando | Para qué sirve |
|---|---|
| `pytest` | Corre las pruebas y muestra la cobertura |
| `ruff check .` | Revisa errores y malas prácticas |
| `ruff check --fix .` | Corrige lo que se puede corregir solo |
| `ruff format .` | Da formato al código |
| `pre-commit run --all-files` | Corre todas las revisiones del commit |

## Estado

- [x] Estructura base con pruebas y CI
- [ ] Primera versión funcional
- [ ] Demo en el README

## Autor

**Iker Rivera**: [riveoca.github.io](https://riveoca.github.io) · [GitHub](https://github.com/riveoca)

Licencia MIT.
