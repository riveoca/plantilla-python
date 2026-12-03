"""Punto de entrada del proyecto."""

import os

from dotenv import load_dotenv


def saludar(nombre: str) -> str:
    """Devuelve un saludo para `nombre`, sin espacios sobrantes.

    Lanza ValueError si el nombre queda vacío.
    """
    limpio = nombre.strip()
    if not limpio:
        raise ValueError("El nombre no puede estar vacío.")
    return f"Hola, {limpio}."


def main() -> None:
    """Lee NOMBRE_USUARIO del archivo .env (o del entorno) y saluda."""
    load_dotenv()
    nombre = os.getenv("NOMBRE_USUARIO", "mundo")
    print(saludar(nombre))


if __name__ == "__main__":
    main()
