# Versionado

Todos mis proyectos usan **[Versionado Semántico (SemVer)](https://semver.org/lang/es/)**.

```
MAYOR.MENOR.PARCHE      →      1.4.2
```

| Número | Cuándo sube | Qué significa para quien lo usa | Ejemplo |
|---|---|---|---|
| **MAYOR** | Cambio importante que rompe lo anterior: se quita o cambia algo de lo que otros dependen | **Sí o sí hay que actualizar** o adaptarse | `1.4.2` → `2.0.0` |
| **MENOR** | Función nueva que no rompe nada | Puede actualizar cuando quiera, todo sigue funcionando | `1.4.2` → `1.5.0` |
| **PARCHE** | Arreglo de un error, sin funciones nuevas | Conviene actualizar, nada cambia de forma | `1.4.2` → `1.4.3` |

Al subir un número, los de su derecha vuelven a cero: `1.4.2` → `1.5.0`, `1.4.2` → `2.0.0`.

## Reglas

- **Primera versión publicada: `1.0.0`.** No uso `0.x`.
- **Etiquetas `vX.Y.Z`** en git (`v1.0.0`, `v1.2.3`) y cada etiqueta se publica como **Release** en GitHub.
- Una versión publicada **no se modifica**: si algo está mal, se arregla en la siguiente.
- La versión tiene que coincidir en todos los archivos del proyecto (`pyproject.toml`, `package.json`, `composer.json`, `Cargo.toml`…).

## Commits y versiones

Los [commits convencionales](https://www.conventionalcommits.org/es/v1.0.0/) indican qué número toca subir:

| Commit | Versión |
|---|---|
| `fix: …` | PARCHE |
| `feat: …` | MENOR |
| `feat!: …` o `BREAKING CHANGE:` en el cuerpo | MAYOR |
| `docs:`, `chore:`, `ci:`, `test:`, `refactor:` | No cambian la versión por sí solos |

Si en una versión hay varios tipos, manda el más alto: un `feat` y tres `fix` → MENOR.

## Publicar una versión

1. Decide el número con las tablas de arriba.
2. Actualiza la versión en los archivos del proyecto y anota los cambios en el `CHANGELOG.md`
   (formato [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/)), si el proyecto lo tiene.
3. Commit y etiqueta:

   ```bash
   git commit -am "chore(release): v1.5.0"
   git tag -a v1.5.0 -m "v1.5.0"
   git push --follow-tags
   ```

4. Publica la Release en GitHub con las notas de esa versión (o deja que lo haga el CI si el
   proyecto tiene un flujo de release).
