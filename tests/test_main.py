import pytest

from mi_proyecto.main import saludar


def test_saluda_con_el_nombre():
    assert saludar("Iker") == "Hola, Iker."


def test_quita_espacios_sobrantes():
    assert saludar("  Iker  ") == "Hola, Iker."


@pytest.mark.parametrize("nombre", ["", "   "])
def test_nombre_vacio_lanza_error(nombre):
    with pytest.raises(ValueError, match="vacío"):
        saludar(nombre)
