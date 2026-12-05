# Cómo usar esta plantilla

Guía para empezar un proyecto nuevo de Python a partir de este repositorio.

## 1. Crear el proyecto

Desde la terminal, con [GitHub CLI](https://cli.github.com/):

```bash
gh repo create riveoca/nombre-del-proyecto --template riveoca/plantilla-python --public --clone
cd nombre-del-proyecto
```

O desde la web: botón **Use this template → Create a new repository**.

## 2. Cambiar el nombre del paquete

La plantilla usa `mi_proyecto` como nombre. Cámbialo por el de tu proyecto (por ejemplo `clima_app`):

1. Renombra la carpeta: `git mv src/mi_proyecto src/clima_app`
2. En `pyproject.toml` cambia:
   - `name = "mi-proyecto"` → `name = "clima-app"`
   - `description` por una línea real
   - el script `mi-proyecto = "mi_proyecto.main:main"` → `clima-app = "clima_app.main:main"`
   - `--cov=mi_proyecto` → `--cov=clima_app`
3. En `tests/` cambia `from mi_proyecto...` por `from clima_app...`
4. En los dos README cambia el título, la descripción y `plantilla-python` en las insignias y en el botón de Codespaces.
   En `.devcontainer/devcontainer.json` cambia `name`.
5. Borra este archivo cuando ya no lo necesites.

Para comprobar que no quedó nada sin cambiar:

```bash
grep -rn "mi_proyecto\|mi-proyecto\|plantilla-python" --exclude-dir=.git .
```

## 3. Preparar el entorno

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
pre-commit install
pytest
```

Desde aquí, cada `git commit` pasa primero por ruff y las demás revisiones.

O ábrelo en **GitHub Codespaces** (botón **Code → Codespaces**): `.devcontainer/devcontainer.json` instala
Python 3.12, las dependencias y pre-commit al crear el entorno.

## 4. Activar la seguridad en GitHub

En el repositorio nuevo, ve a **Settings → Advanced Security** y activa:

- **Dependabot alerts**: avisa cuando una dependencia tiene una vulnerabilidad conocida.
- **Dependabot security updates**: abre solo los PR que la corrigen.
- **Secret scanning** y **Push protection**: bloquean el push si subes una clave o un token por error.
- **CodeQL analysis** en modo **Default**: revisa el código en busca de vulnerabilidades.

Las actualizaciones normales de versiones ya vienen configuradas en `.github/dependabot.yml`.

## 5. Flujo de trabajo diario

1. **Issue**: crea un issue con la plantilla "Tarea". Si su tamaño es "Grande", divídela antes.
2. **Rama**: `git switch -c feat/nombre-corto` (usa `fix/` para errores).
3. **Commits convencionales**: mensajes cortos que digan qué cambia.
   - `feat: agrega exportación a CSV`
   - `fix: corrige el cálculo de festivos`
   - `docs: explica la instalación en Windows`
   - `test: cubre el caso de nombre vacío`
   - `chore: actualiza dependencias`
4. **PR**: `git push -u origin feat/nombre-corto` y abre el pull request. Escribe `Closes #N` para que cierre el issue.
5. **CI ✅**: espera a que pasen ruff, el formato y las pruebas.
6. **Merge**: une el PR a `main` y borra la rama.
7. **Versión**: al publicar, sube la versión con SemVer según [VERSIONADO.md](VERSIONADO.md).
